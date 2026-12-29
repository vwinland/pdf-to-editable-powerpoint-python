# PDF to PowerPoint: A Little Digital Archaeology

This repository accompanies the DEV.to article of the same name. The article
is an experiment comparing what two PDF export settings preserve when a
fictional six-slide presentation is reconstructed as PowerPoint. The repository
contains the PDF exports, conversion code, and representative outputs. The original PowerPoint deck is not included.

## Research materials

- Primary accessibility-tagged PDF:
  [`samples/floppy_disk_solutions.pdf`](samples/floppy_disk_solutions.pdf)
- Print-oriented PDF export:
  [`samples/floppy_disk_solutions_print.pdf`](samples/floppy_disk_solutions_print.pdf)
- Published conversion examples:
  [`examples/floppy_disk_solutions_image_based.pptx`](examples/floppy_disk_solutions_image_based.pptx) and
  [`examples/floppy_disk_solutions_reconstructed.pptx`](examples/floppy_disk_solutions_reconstructed.pptx)

The primary PDF contains accessibility tags. The print-to-PDF version is
untagged and supports the comparison of export methods. Published examples are
based on the primary PDF. Trial Structured Output may display an Apryse
watermark.

Both published PDF samples have empty standard metadata fields.

## Experimental findings and limitations

- The image-based result has one full-slide picture per page. It preserves the
  page's appearance but not independently editable text, chart, or table cells.
- Apryse Structured Output produced editable text, pictures, shapes, and a
  table, but did not recover the chart as a native PowerPoint chart. Chart
  labels and graphics could be adjusted individually; changing chart data
  required rebuilding a native chart.
- Across nine editing tasks, the two PDF export settings had equivalent
  practical outcomes for this fixture: eight direct edits succeeded, while
  chart updates used a manual shape-and-label workaround. This is not a claim
  that the PDFs or resulting presentations are structurally identical, or that
  PDF tags are generally irrelevant.
- The image-based deck used 13.333 × 7.5 inch slides and 2000 × 1125 pixel
  images on all six slides. Compared with the recorded image baseline, no
  missing content or material visible differences were found. Pixel-level
  rasterization differences remained: mean absolute grayscale differences of
  0.55–1.78/255, with 1.30–4.25% of pixels differing by more than 5/255.

These are observations from one fictional presentation, one tested environment,
and the recorded manual editing tasks—not guarantees for other files or
presentations. Uneven spacing between slide 2 bullets and a trial watermark
were observed.

## Reproducibility

The validated environment was **macOS ARM64, Python 3.9.6/ARM64, and Apryse SDK
12.3.0**. `requirements.txt` pins the direct and resolved transitive Python
packages used for that environment; it is not a cross-platform lockfile.
Structured Output is a separate manual download, not installed by pip. Its
module release was not independently established; the SDK/module pairing was
validated empirically with SDK 12.3.0.

For the Structured Output workflow, copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Set `APRYSE_SDK_LICENSE_KEY` in `.env` (the script also accepts
`APRYSE_LICENSE_KEY`), or provide the key in the process environment. Never
commit `.env` or share its contents.

Create an environment and install dependencies from the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt \
  --extra-index-url https://pypi.apryse.com
```

For Structured Output, download the module for macOS ARM64 from the
[Apryse module documentation](https://docs.apryse.com/core/learn-more/modules.md#structured-output-module)
and keep its files outside this repository. Configure a trial or commercial
license as described above. Evaluation output in the tested setup included a
watermark; obtain the appropriate commercial license for production use.

Run the image-based conversion for either export:

```bash
.venv/bin/python pdf_to_image_pptx.py \
  samples/floppy_disk_solutions.pdf \
  output/image_based.pptx
.venv/bin/python pdf_to_image_pptx.py \
  samples/floppy_disk_solutions_print.pdf \
  output/image_based_print.pptx
```

Run Structured Output with the extracted module's `Lib` directory:

```bash
.venv/bin/python apryse_pdf_to_pptx.py \
  samples/floppy_disk_solutions.pdf \
  output/structured_output.pptx \
  --module-lib "$HOME/Downloads/Lib"
```

The scripts create `output/` as needed. It is ignored by git for local results;
the checked-in examples are in `examples/`.

Run tests and inspect generated slide objects:

```bash
.venv/bin/python -m pytest -q
.venv/bin/python inspect_pptx.py output/image_based.pptx
.venv/bin/python inspect_pptx.py output/structured_output.pptx
```

## Licensing

The MIT license in [`LICENSE`](LICENSE) applies to the original tutorial code
and fictional sample documents. Third-party dependencies and Apryse products
remain subject to their own terms. Apryse SDK and Structured Output are
proprietary and are not redistributed here. See
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for the dependency inventory
and upstream notices; it is not Legal approval or a determination that the
dependency set meets any organization's policy.

## Official documentation

- [pypdfium2 usage, licensing, and installation](https://pypdfium2.readthedocs.io/en/stable/readme.html)
- [pypdfium2 supported platforms](https://pypdfium2.readthedocs.io/en/stable/platforms.html)
- [pypdfium2 4.30.0 release metadata](https://pypi.org/project/pypdfium2/4.30.0/)
- [PDFium upstream license](https://pdfium.googlesource.com/pdfium/+/refs/heads/main/LICENSE)
- [Pillow 11.3.0 license](https://github.com/python-pillow/Pillow/blob/11.3.0/LICENSE)
- [Apryse Python SDK setup](https://docs.apryse.com/core/get-started/languages/python3)
- [PDF-to-Office conversion API](https://docs.apryse.com/core/conversion/convert-to-office.md)
- [Structured Output module](https://docs.apryse.com/core/learn-more/modules.md#structured-output-module)
- [Apryse evaluation and trial period](https://docs.apryse.com/core/learn-more/demo.md)

## Author

Created by Vanna Winland, Developer Writer at Apryse,
as a companion project to the DEV.to article
"PDF to PowerPoint in Python: A Little Digital Archaeology."