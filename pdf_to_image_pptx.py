#!/usr/bin/env python3
"""Render each PDF page into a full-slide picture in a new PowerPoint file."""

from __future__ import annotations

import argparse
from io import BytesIO
from pathlib import Path

import pypdfium2 as pdfium
from pptx import Presentation
from pptx.util import Inches


def convert_pdf_to_image_pptx(
    input_pdf: Path, output_pptx: Path, dpi: int = 150
) -> None:
    if dpi <= 0:
        raise ValueError("dpi must be a positive integer")

    document = pdfium.PdfDocument(input_pdf)
    try:
        if len(document) == 0:
            raise ValueError(f"PDF contains no pages: {input_pdf}")

        page_sizes = []
        for page_number in range(len(document)):
            page = document[page_number]
            try:
                page_sizes.append(page.get_size())
            finally:
                page.close()

        aspect_ratio = page_sizes[0][0] / page_sizes[0][1]
        for page_number, (page_width, page_height) in enumerate(
            page_sizes[1:], start=2
        ):
            ratio = page_width / page_height
            if abs(ratio - aspect_ratio) > 0.001:
                raise ValueError(
                    f"Page {page_number} has a different aspect ratio; "
                    "PowerPoint uses one slide size for the whole deck"
                )

        slide_width = Inches(13.333333)
        slide_height = int(slide_width / aspect_ratio)
        presentation = Presentation()
        presentation.slide_width = slide_width
        presentation.slide_height = slide_height
        blank_layout = presentation.slide_layouts[6]
        scale = dpi / 72

        for page_number in range(len(document)):
            page = document[page_number]
            try:
                bitmap = page.render(
                    scale=scale,
                    rotation=0,
                    fill_color=(255, 255, 255, 255),
                )
                try:
                    image = bitmap.to_pil()
                    try:
                        with BytesIO() as image_bytes:
                            image.save(image_bytes, format="PNG")
                            png_data = image_bytes.getvalue()
                    finally:
                        image.close()
                finally:
                    bitmap.close()

                slide = presentation.slides.add_slide(blank_layout)
                slide.shapes.add_picture(
                    BytesIO(png_data),
                    left=0,
                    top=0,
                    width=slide_width,
                    height=slide_height,
                )
            finally:
                page.close()

        output_pptx.parent.mkdir(parents=True, exist_ok=True)
        presentation.save(output_pptx)
    finally:
        document.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_pdf", type=Path)
    parser.add_argument("output_pptx", type=Path)
    parser.add_argument("--dpi", type=int, default=150)
    args = parser.parse_args()
    convert_pdf_to_image_pptx(args.input_pdf, args.output_pptx, args.dpi)
    print(f"Created {args.output_pptx}")


if __name__ == "__main__":
    main()
