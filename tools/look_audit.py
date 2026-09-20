#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Split a game screenshot so Look is judged from evidence, not a whole-frame vibe.

Vision models (and people in a hurry) inventory objects on a full PNG and miss
HUD vs stage, corner chrome, grouping, and visual weight. This writes region
crops, a squint blur, a weight map, and measurable luma stats.

Usage:
  python look_audit.py SCREEN.png --out qa-shots/look/home

Then Read: squint.png, weight.png, crop_center.png, crop_top.png,
crop_bottom.png, crop_tl.png, crop_tr.png, crop_bl.png, crop_br.png.
Look claims must cite a crop or a number from metrics.json / REPORT.md.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BAND_TOP = 0.18
BAND_BOTTOM = 0.22
BAND_SIDE = 0.16
CORNER_W = 0.28
CORNER_H = 0.22
FRAME = 0.12


def to_rgb(im: Image.Image) -> Image.Image:
    if im.mode == "RGB":
        return im
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, (8, 8, 10))
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def as_luma_grid(gray: Image.Image) -> list[list[float]]:
    w, h = gray.size
    data = gray.tobytes()
    return [[data[y * w + x] / 255.0 for x in range(w)] for y in range(h)]


def region_mean(luma, x0, y0, x1, y1) -> float:
    w = x1 - x0
    h = y1 - y0
    if w <= 0 or h <= 0:
        return 0.0
    total = 0.0
    n = 0
    for y in range(y0, y1):
        row = luma[y]
        for x in range(x0, x1):
            total += row[x]
            n += 1
    return total / n if n else 0.0


def brightest_centroid(luma, w: int, h: int, keep: float = 0.12) -> tuple[float, float]:
    flat = [v for row in luma for v in row]
    if not flat:
        return 0.5, 0.5
    thresh = sorted(flat)[max(0, int(len(flat) * (1.0 - keep)))]
    sx = sy = n = 0
    for y in range(h):
        row = luma[y]
        for x in range(w):
            if row[x] >= thresh:
                sx += x
                sy += y
                n += 1
    if not n:
        return 0.5, 0.5
    return sx / n / w, sy / n / h


def zone_name(fx: float, fy: float) -> str:
    col = "left" if fx < 0.33 else ("right" if fx > 0.67 else "center")
    row = "top" if fy < 0.33 else ("bottom" if fy > 0.67 else "mid")
    if row == "mid" and col == "center":
        return "center"
    return f"{row}-{col}"


def font(size: int):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except OSError:
        return ImageFont.load_default()


def save_crop(rgb: Image.Image, box, dest: Path) -> None:
    rgb.crop(box).save(dest)


def heat_map(luma, w: int, h: int) -> Image.Image:
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        row = luma[y]
        for x in range(w):
            v = row[x]
            if v < 0.33:
                t = v / 0.33
                px[x, y] = (0, int(40 + 80 * t), int(80 + 140 * t))
            elif v < 0.66:
                t = (v - 0.33) / 0.33
                px[x, y] = (int(40 + 180 * t), int(160 + 80 * t), int(40 * (1 - t)))
            else:
                t = (v - 0.66) / 0.34
                px[x, y] = (255, int(220 - 180 * t), 20)
    return im


def overlay_grid(rgb: Image.Image) -> Image.Image:
    im = rgb.copy()
    d = ImageDraw.Draw(im, "RGBA")
    w, h = im.size
    gold = (232, 192, 112, 200)
    cyan = (120, 200, 255, 180)
    for i in (1, 2):
        d.line([(w * i / 3, 0), (w * i / 3, h)], fill=gold, width=2)
        d.line([(0, h * i / 3), (w, h * i / 3)], fill=gold, width=2)
    inset = (
        int(w * FRAME),
        int(h * FRAME),
        w - int(w * FRAME),
        h - int(h * FRAME),
    )
    d.rectangle(inset, outline=cyan, width=3)
    d.rectangle((0, 0, w - 1, int(h * BAND_TOP)), outline=(255, 90, 90, 220), width=2)
    d.rectangle((0, h - int(h * BAND_BOTTOM), w - 1, h - 1), outline=(255, 90, 90, 220), width=2)
    f = font(max(14, w // 48))
    d.text((8, 8), "TOP HUD", fill=(255, 210, 210, 255), font=f)
    d.text((8, h - int(h * BAND_BOTTOM) + 8), "BOTTOM / THUMB", fill=(255, 210, 210, 255), font=f)
    d.text((int(w * 0.36), int(h * 0.48)), "STAGE", fill=(220, 230, 255, 255), font=f)
    return im


def hints(metrics: dict) -> list[str]:
    out = []
    q = metrics["quadrants"]
    spread = max(q.values()) - min(q.values())
    dark = metrics["luma_mean"] < 0.20
    if spread < 0.06 and not dark:
        out.append("quadrants nearly equal luma — possible brick-wall / no figure")
    bands = metrics["bands"]
    if bands["top"]["mean"] > metrics["center_mean"] + 0.08:
        out.append("top band brighter than stage — HUD may be stealing figure")
    if bands["bottom"]["mean"] > metrics["center_mean"] + 0.08:
        out.append("bottom band brighter than stage — chrome/CTA fighting the playfield")
    if metrics["luma_std"] < 0.10 and not dark:
        out.append("low luma std — flat, weak contrast / hierarchy")
    if metrics["chrome_pressure"] > 0.12:
        out.append("outer frame much busier than inner — edge-hugging chrome")
    fx, fy = metrics["focal"]["x"], metrics["focal"]["y"]
    if fy < 0.18 or fy > 0.82 or fx < 0.12 or fx > 0.88:
        out.append(f"brightest mass in {metrics['focal']['zone']} — 1s eye may miss the stage")
    if not out:
        out.append("no automatic red flags; still Read crops — script cannot judge taste")
    return out


def audit(src: Path, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    rgb = to_rgb(Image.open(src))
    w, h = rgb.size
    sample_w = min(w, 320)
    sample_h = max(1, int(h * sample_w / w))
    gray_small = rgb.convert("L").resize((sample_w, sample_h), Image.BILINEAR)
    luma = as_luma_grid(gray_small)
    sw, sh = sample_w, sample_h
    mean = sum(sum(row) for row in luma) / (sw * sh)
    var = sum((v - mean) ** 2 for row in luma for v in row) / (sw * sh)
    std = math.sqrt(var)
    fx, fy = brightest_centroid(luma, sw, sh)

    boxes = {
        "top": (0, 0, w, int(h * BAND_TOP)),
        "bottom": (0, h - int(h * BAND_BOTTOM), w, h),
        "left": (0, 0, int(w * BAND_SIDE), h),
        "right": (w - int(w * BAND_SIDE), 0, w, h),
        "center": (
            int(w * BAND_SIDE),
            int(h * BAND_TOP),
            w - int(w * BAND_SIDE),
            h - int(h * BAND_BOTTOM),
        ),
        "tl": (0, 0, int(w * CORNER_W), int(h * CORNER_H)),
        "tr": (w - int(w * CORNER_W), 0, w, int(h * CORNER_H)),
        "bl": (0, h - int(h * CORNER_H), int(w * CORNER_W), h),
        "br": (w - int(w * CORNER_W), h - int(h * CORNER_H), w, h),
    }

    bands = {}
    scale_x = sw / w
    scale_y = sh / h

    def box_s(box):
        x0, y0, x1, y1 = box
        return (
            int(x0 * scale_x),
            int(y0 * scale_y),
            max(int(x0 * scale_x) + 1, int(x1 * scale_x)),
            max(int(y0 * scale_y) + 1, int(y1 * scale_y)),
        )

    for name in ("top", "bottom", "left", "right"):
        bands[name] = {"mean": round(region_mean(luma, *box_s(boxes[name])), 4)}
    center_mean = region_mean(luma, *box_s(boxes["center"]))
    quadrants = {
        k: round(region_mean(luma, *box_s(boxes[k])), 4) for k in ("tl", "tr", "bl", "br")
    }
    frame_mean = (
        bands["top"]["mean"]
        + bands["bottom"]["mean"]
        + bands["left"]["mean"]
        + bands["right"]["mean"]
    ) / 4
    chrome_pressure = round(frame_mean - center_mean, 4)

    rgb.save(out / "full.png")
    overlay_grid(rgb).save(out / "overlay_grid.png")
    blur_r = max(8, min(w, h) // 48)
    rgb.filter(ImageFilter.GaussianBlur(blur_r)).save(out / "squint.png")
    heat = heat_map(luma, sw, sh).resize((w, h), Image.NEAREST)
    hd = ImageDraw.Draw(heat)
    px, py = int(fx * w), int(fy * h)
    hd.ellipse((px - 14, py - 14, px + 14, py + 14), outline=(255, 255, 255), width=3)
    hd.line((px - 22, py, px + 22, py), fill=(255, 255, 255), width=2)
    hd.line((px, py - 22, px, py + 22), fill=(255, 255, 255), width=2)
    heat.save(out / "weight.png")
    for name, box in boxes.items():
        save_crop(rgb, box, out / f"crop_{name}.png")

    metrics = {
        "source": str(src.resolve()),
        "width": w,
        "height": h,
        "aspect": round(w / h, 4),
        "luma_mean": round(mean, 4),
        "luma_std": round(std, 4),
        "bands": bands,
        "quadrants": quadrants,
        "center_mean": round(center_mean, 4),
        "chrome_pressure": chrome_pressure,
        "focal": {"x": round(fx, 4), "y": round(fy, 4), "zone": zone_name(fx, fy)},
    }
    metrics["hints"] = hints(metrics)
    (out / "metrics.json").write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    report = [
        f"# Look audit — `{src.name}`",
        "",
        f"- size: {w}×{h} (aspect {metrics['aspect']})",
        f"- luma mean/std: {metrics['luma_mean']} / {metrics['luma_std']}",
        f"- 1s focal candidate: ({metrics['focal']['x']:.2f}, {metrics['focal']['y']:.2f}) {metrics['focal']['zone']}",
        f"- chrome_pressure (frame − center): {chrome_pressure}",
        "",
        "## Quadrants (tl tr / bl br)",
        f"`{quadrants['tl']}` `{quadrants['tr']}`",
        f"`{quadrants['bl']}` `{quadrants['br']}`",
        "",
        "## Hints (script, not taste)",
    ]
    report.extend(f"- {h}" for h in metrics["hints"])
    report.extend(
        [
            "",
            "## Read these next (mandatory)",
            "- `squint.png` — figure–ground; if two blobs scream, hierarchy failed",
            "- `weight.png` — white cross = brightest mass; should sit on the intended figure",
            "- `crop_center.png` — stage / primary content",
            "- `crop_top.png` `crop_bottom.png` — HUD / thumb CTA",
            "- `crop_tl.png` `crop_tr.png` `crop_bl.png` `crop_br.png` — corner chrome",
            "",
            "Cite a crop filename or a number above in every Look fail. Uncited 'looks fine' is not Look.",
            "",
        ]
    )
    (out / "REPORT.md").write_text("\n".join(report), encoding="utf-8")
    return metrics


def main() -> None:
    p = argparse.ArgumentParser(description="Region crops + weight map for game Look QA")
    p.add_argument("screenshot", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if not args.screenshot.exists():
        raise SystemExit(f"missing screenshot: {args.screenshot}")
    m = audit(args.screenshot, args.out)
    print(json.dumps({k: m[k] for k in ("width", "height", "focal", "chrome_pressure", "hints")}, ensure_ascii=False, indent=2))
    print(f"wrote {args.out.resolve()}")


if __name__ == "__main__":
    main()
