#!/usr/bin/env python3
"""Fetch and rasterise Goodnotes public-share page ink.

This intentionally stores no document token.  It refreshes the short-lived token
from the public metadata endpoint for every run and only writes page PNGs.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import math
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from PIL import Image, ImageDraw
from goodparse.page import parse_page


SHARE_ID = "MJbDtYQRseZYpHrdMvT74z"
API = "https://api.goodnotes.com"
OUT_SIZE = (1583, 2048)


def _varint(value: int) -> bytes:
    out = bytearray()
    while value > 127:
        out.append((value & 127) | 128)
        value >>= 7
    out.append(value)
    return bytes(out)


def metadata() -> dict:
    with urllib.request.urlopen(f"{API}/v3/documents/{SHARE_ID}", timeout=60) as response:
        return json.load(response)["document"]


def fetch_page(document: dict, number: int) -> tuple[int, bytes]:
    page_id = document["pageIds"][number - 1]
    group_id = document["pages"][page_id]["groupId"]
    query = urllib.parse.urlencode(
        {
            "documentToken": document["documentToken"],
            "schemaVersion": document["schemaVersion"],
            "since": "0",
        }
    )
    url = (
        f"{API}/users/{document['userId']}/documents/{document['documentId']}"
        f"/{document['shareId']}/getNotes/{group_id}?{query}"
    )
    request = urllib.request.Request(url, method="POST", data=b"")
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = json.load(response)
    records = []
    for note in payload.get("notes", []):
        for key in ("descPayload", "itemPayload"):
            record = base64.b64decode(note[key])
            records.append(_varint(len(record)) + record)
    return number, b"".join(records)


def _rgba(color: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    return tuple(max(0, min(255, round(value * 255))) for value in color)


def render_page(document: dict, number: int, raw: bytes, destination: Path) -> None:
    page_id = document["pageIds"][number - 1]
    info = document["pages"][page_id]
    width = float(info["dimension"]["width"])
    height = float(info["dimension"]["height"])
    page = parse_page(raw, {}, (width, height), (width, height))
    sx, sy = OUT_SIZE[0] / width, OUT_SIZE[1] / height

    bg = (255, 255, 255, 255)
    template = info.get("canvasTemplate") or {}
    for style in ("dot", "grid"):
        values = template.get(style)
        if values and values.get("backgroundColor"):
            bg = _rgba(tuple(values["backgroundColor"].get(k, 1.0) for k in "rgba"))
            break
    image = Image.new("RGBA", OUT_SIZE, bg)

    # Goodnotes' default dot/grid spacing is close to 18 canvas units.
    fg = (221, 221, 221, 205)
    spacing = 18.0
    if template.get("grid"):
        draw = ImageDraw.Draw(image, "RGBA")
        for x in range(round(spacing * sx), OUT_SIZE[0], round(spacing * sx)):
            draw.line((x, 0, x, OUT_SIZE[1]), fill=fg, width=1)
        for y in range(round(spacing * sy), OUT_SIZE[1], round(spacing * sy)):
            draw.line((0, y, OUT_SIZE[0], y), fill=fg, width=1)
    elif template.get("dot"):
        draw = ImageDraw.Draw(image, "RGBA")
        for y in range(round(spacing * sy), OUT_SIZE[1], round(spacing * sy)):
            for x in range(round(spacing * sx), OUT_SIZE[0], round(spacing * sx)):
                draw.ellipse((x - 1, y - 1, x + 1, y + 1), fill=fg)

    for stroke in page.strokes:
        if len(stroke.points) < 2:
            continue
        layer = Image.new("RGBA", OUT_SIZE, (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer, "RGBA")
        points = [(x * sx, y * sy) for x, y, _ in stroke.points]
        widths = [w * (sx + sy) / 2 for _, _, w in stroke.points]
        color = _rgba(stroke.color)
        if stroke.fill:
            draw.polygon(points, fill=_rgba(stroke.fill))
        # Variable-width segments retain pressure variation without depending on
        # a platform renderer.
        for index in range(1, len(points)):
            width_px = max(1, round((widths[index - 1] + widths[index]) / 2))
            draw.line((points[index - 1], points[index]), fill=color, width=width_px)
        image = Image.alpha_composite(image, layer)

    destination.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(destination, "PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=10)
    args = parser.parse_args()
    document = metadata()
    if args.end > len(document["pageIds"]):
        raise SystemExit(f"document has only {len(document['pageIds'])} pages")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(fetch_page, document, number): number for number in range(args.start, args.end + 1)}
        for job in as_completed(jobs):
            number, raw = job.result()
            render_page(document, number, raw, args.out / f"page-{number:03d}.png")
            print(f"rendered page {number}: {len(raw)} bytes", flush=True)


if __name__ == "__main__":
    main()
