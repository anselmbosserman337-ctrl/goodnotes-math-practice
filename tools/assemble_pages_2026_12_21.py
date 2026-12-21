#!/usr/bin/env python3
"""Assemble current page screenshots by stable page ID, then overlay rerenders."""

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD_IMAGES = ROOT / "_site" / "pages"
RERENDERED = Path("/tmp/goodnotes-20261221")
NEW_RERENDERED = Path("/tmp/goodnotes-late13-20261221")
DESTINATION = Path("/tmp/goodnotes-pages")


def main():
    reviewed = json.loads((ROOT / "monitor" / "reviewed.json").read_text())
    latest = json.loads((ROOT / "monitor" / "latest.json").read_text())
    old_number = {page["id"]: page["page"] for page in reviewed["pages"]}
    DESTINATION.mkdir(parents=True, exist_ok=True)
    for page in latest["pages"]:
        number = page["page"]
        destination = DESTINATION / f"page-{number:03d}.png"
        previous = old_number.get(page["id"])
        # Rerenders were produced against the previous stable ordering. Select
        # them by that ordering so later insertions cannot attach the wrong image.
        rerender_number = previous if previous is not None else number
        rerender = ((RERENDERED if previous is not None else NEW_RERENDERED)
                    / f"page-{rerender_number:03d}.png")
        if rerender.exists():
            shutil.copy2(rerender, destination)
            continue
        if previous is None:
            raise SystemExit(f"new page {number} has no rerender")
        shutil.copy2(OLD_IMAGES / f"page-{previous:03d}.png", destination)
    files = list(DESTINATION.glob("page-*.png"))
    if len(files) != len(latest["pages"]):
        raise SystemExit(f"assembled {len(files)} images for {len(latest['pages'])} pages")
    print(f"assembled {len(files)} stable page images")


if __name__ == "__main__":
    main()
