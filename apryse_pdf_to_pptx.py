#!/usr/bin/env python3
"""Convert a PDF to PowerPoint with Apryse Structured Output."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from dotenv import load_dotenv


def convert_pdf_to_editable_pptx(
    input_pdf: Path, output_pptx: Path, module_lib: Path | None = None
) -> None:
    load_dotenv(Path(__file__).with_name(".env"), override=False)
    license_key = os.environ.get("APRYSE_SDK_LICENSE_KEY") or os.environ.get(
        "APRYSE_LICENSE_KEY"
    )
    if not license_key:
        raise RuntimeError(
            "Set APRYSE_SDK_LICENSE_KEY or APRYSE_LICENSE_KEY in the process "
            "environment or workspace .env file"
        )

    from apryse_sdk import (
        Convert,
        PDFNet,
        PowerPointOutputOptions,
        StructuredOutputModule,
    )

    PDFNet.Initialize(license_key)
    try:
        if module_lib is not None:
            if not module_lib.is_dir():
                raise FileNotFoundError(f"Module Lib directory not found: {module_lib}")
            PDFNet.AddResourceSearchPath(str(module_lib))
        if not StructuredOutputModule.IsModuleAvailable():
            raise RuntimeError(
                "Structured Output module is unavailable; install the module "
                "matching this SDK and pass its Lib directory with --module-lib"
            )

        output_pptx.parent.mkdir(parents=True, exist_ok=True)
        options = PowerPointOutputOptions()
        Convert.ToPowerPoint(str(input_pdf), str(output_pptx), options)
        if not output_pptx.is_file() or output_pptx.stat().st_size == 0:
            raise RuntimeError(f"Apryse did not create a PPTX file: {output_pptx}")
    finally:
        PDFNet.Terminate()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_pdf", type=Path)
    parser.add_argument("output_pptx", type=Path)
    parser.add_argument(
        "--module-lib",
        type=Path,
        help="Path to the extracted Structured Output module's Lib directory",
    )
    args = parser.parse_args()
    convert_pdf_to_editable_pptx(
        args.input_pdf, args.output_pptx, module_lib=args.module_lib
    )
    print(f"Created {args.output_pptx}")


if __name__ == "__main__":
    main()
