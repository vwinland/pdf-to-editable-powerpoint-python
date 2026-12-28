#!/usr/bin/env python3
"""Report basic editable-object inventory for each slide in a PPTX file."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def inventory_pptx(path: Path) -> dict[str, object]:
    presentation = Presentation(path)
    slides = []
    for slide_number, slide in enumerate(presentation.slides, start=1):
        types = Counter(shape.shape_type.name for shape in slide.shapes)
        text_shapes = sum(bool(shape.has_text_frame and shape.text.strip()) for shape in slide.shapes)
        tables = sum(shape.has_table for shape in slide.shapes)
        charts = sum(shape.has_chart for shape in slide.shapes)
        pictures = types[MSO_SHAPE_TYPE.PICTURE.name]
        groups = types[MSO_SHAPE_TYPE.GROUP.name]
        slides.append(
            {
                "slide": slide_number,
                "shape_types": dict(sorted(types.items())),
                "text_shapes": text_shapes,
                "pictures": pictures,
                "tables": tables,
                "charts": charts,
                "groups": groups,
            }
        )

    return {
        "file": str(path),
        "slide_count": len(presentation.slides),
        "slide_width_inches": round(presentation.slide_width / 914400, 3),
        "slide_height_inches": round(presentation.slide_height / 914400, 3),
        "slides": slides,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    args = parser.parse_args()
    print(json.dumps(inventory_pptx(args.pptx), indent=2))


if __name__ == "__main__":
    main()
