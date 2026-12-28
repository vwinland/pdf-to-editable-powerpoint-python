# Reconstructing Editable PowerPoint Slides from PDF with Python

This repository contains two reproducible approaches for rebuilding PowerPoint
slides from a PDF export of an existing presentation:

1. **Image-based conversion** renders each PDF page into one full-slide image.
   The slide looks like the PDF page, but its text, charts, and table cells are
   not separate editable objects.
2. **Apryse Structured Output conversion** reconstructs PDF content as
   PowerPoint objects. It can produce editable text, pictures, shapes, and
   tables, but it does not recover the original PowerPoint file or necessarily
   preserve every native object.

The samples are two PDF exports of the same fictional six-slide training deck:
one accessibility-oriented export and one “Best for printing” export. Standard
PDF metadata fields are empty in both repository copies. Page text, rendered
pixels, and the accessibility export's structure tags were verified unchanged.
No reference PowerPoint file is included.

## Requirements and tested environment

The validated environment was **macOS ARM64, Python 3.9.6/ARM64, and Apryse
SDK 12.3.0**. The versions pinned in `requirements.txt` are:

| Package | Version | Used for |
|---|---:|---|
| pypdfium2 | 4.30.0 | PDF page sizing and rendering |
| Pillow | 11.3.0 | Encoding rendered pages as PNG images |
| python-pptx | 1.0.2 | Creating image-based PPTX and inspecting PPTX files |
| apryse-sdk | 12.3.0 | Apryse PDF-to-PowerPoint conversion |
| python-dotenv | 1.1.1 | Reading the local `.env` file |
| pytest | 8.3.5 | Tests |

`requirements.txt` also pins the resolved transitive Python dependencies for
this tested environment. These pins are not a cross-platform lockfile.

Use the native macOS build of Python for this ARM64 setup. The image converter
uses the `pypdfium2` 4.30.0 wheel
`pypdfium2-4.30.0-py3-none-macosx_11_0_arm64.whl`, which bundles PDFium
126.0.6462.0 (build 6462). The wheel's SHA-256 is
`4e55689f4b06e2d2406203e771f78789bd4f190731b5d57383d05cf611d829de`.

The Apryse Structured Output module is a separate manual download; it is not
installed by pip. The module release identifier was not independently
established, and Apryse does not publish a compatibility matrix for the
SDK/module pairing. This installation was validated empirically with SDK
12.3.0.

Check the local interpreter and CPU architecture before setup:

```bash
python3 --version
uname -m
```

The validated values were Python 3.9.6 and `arm64`. Other Python versions or
architectures were not validated in this experiment.

## Setup

### 1. Create an environment and install Python dependencies

From the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt \
  --extra-index-url https://pypi.apryse.com
```

The extra package index is required to install `apryse-sdk`.

### 2. Configure the Apryse license

Copy the example file and edit the local `.env` to add your own trial or
commercial key:

```bash
cp .env.example .env
```

Set `APRYSE_SDK_LICENSE_KEY` in `.env`, or set it in the process environment.
The conversion script also accepts `APRYSE_LICENSE_KEY` for compatibility with
existing setups. Never commit `.env` or share its contents. `.gitignore`
excludes it.

Apryse's Server/Desktop evaluation is documented as 40 active-use days.
Commercial licensing is required for production use. The tested trial output
included a visible Apryse watermark; the documentation consulted does not
specify a PDF-to-PowerPoint page limit or guarantee trial watermark behavior.

### 3. Download and configure Structured Output

Download the **Structured Output module for macOS ARM64** from Apryse's
[official module page](https://docs.apryse.com/core/learn-more/modules.md#structured-output-module).
This is a manual download, separate from the Python package. Extract it locally
and preserve the complete `Lib` directory structure, including the module and
any accompanying resources such as `tessdata`. Do not add the proprietary
module files to this repository.

In the validated extraction, the resource directory was
`$HOME/Downloads/Lib`, containing `MacOS/StructuredOutput` and
`MacOS/tessdata`. Pass the extracted `Lib` directory to the converter. The
script registers it with Apryse's resource search path and checks
`StructuredOutputModule.IsModuleAvailable()` before conversion.

Apryse's documentation lists Structured Output for macOS ARM64 and describes
manual module registration. It does not expose a fixed direct archive URL;
download availability may require an Apryse account.

## Required conversion workflows

Create the `output/` directory automatically by running either converter.

### Image-based baseline

```bash
.venv/bin/python image_to_pptx.py \
  samples/accessibility_export.pdf \
  output/image_based.pptx
```

Optional: run it against the print-export sample:

```bash
.venv/bin/python image_to_pptx.py \
  samples/print_export.pdf \
  output/image_based_print.pptx
```

### Apryse Structured Output

With `.env` configured and the module extracted as described above:

```bash
.venv/bin/python apryse_pdf_to_pptx.py \
  samples/accessibility_export.pdf \
  output/structured_output.pptx \
  --module-lib "$HOME/Downloads/Lib"
```

Optional: convert the print-export sample using the same SDK, module, and
settings:

```bash
.venv/bin/python apryse_pdf_to_pptx.py \
  samples/print_export.pdf \
  output/structured_output_print.pptx \
  --module-lib "$HOME/Downloads/Lib"
```

The required Apryse steps are installing the SDK package, obtaining the
separate Structured Output module, providing a valid license, and running the
converter. Inspection and comparison commands below are optional validation,
not conversion prerequisites.

## Sample PowerPoint files

The repository includes two generated examples based on the fictional sample
PDFs:

- [Image-based PowerPoint](output/image_based.pptx) — one full-slide image per
  PDF page.
- [Structured Output PowerPoint](output/structured_output_revalidated.pptx) —
  editable text, pictures, shapes, and a table. Trial output may include an
  Apryse watermark.

## Optional validation

Run the included tests:

```bash
.venv/bin/python -m pytest -q
```

Inspect the resulting slide-object inventory:

```bash
.venv/bin/python inspect_pptx.py output/image_based.pptx
.venv/bin/python inspect_pptx.py output/structured_output.pptx
```

## Implementation overview

- `image_to_pptx.py` renders each PDF page with PDFium through `pypdfium2`,
  encodes the bitmap with Pillow, and inserts it as the only full-slide picture
  in a new PowerPoint slide.
- `apryse_pdf_to_pptx.py` initializes Apryse, registers the module resource
  directory, verifies Structured Output availability, and calls the
  PDF-to-PowerPoint conversion API.
- `inspect_pptx.py` is an optional, experimental PPTX validation utility. It is
  not required to convert a PDF. The PDF-structure comparison utility used in
  the validation work is not included because it is not needed by either
  conversion workflow.
- `tests/test_image_to_pptx.py` checks image conversion behavior and the
  Apryse runner's missing-license error; it does not execute Apryse conversion.

## Findings and limitations

In this six-slide test, the image-based deck contained one picture per slide.
The Apryse output exposed editable text and pictures and included an editable
table, but did not retain the source chart as a native PowerPoint chart. Chart
labels and graphical elements could be adjusted individually; editing
underlying chart data required reconstructing a native chart.

The two PDF export settings produced equivalent practical outcomes for the
nine tested editing tasks in this fixture and environment: eight direct edits
succeeded, and visual chart updates used a manual shape/label workaround.
This does not mean the generated presentations were structurally or visually
identical, that PDF tags are generally irrelevant, or that native chart
functionality was recovered. The screenshot could be replaced independently;
individual table cells could be edited. Uneven spacing between slide 2 bullets
and a trial watermark were observed.

These are results for one six-slide presentation, one tested environment, and
the recorded manual tasks—not a guarantee for other PDFs or presentations.

The pypdfium2 image output was compared with the earlier image-based baseline.
Both have the same slide dimensions (12191999 × 6859714 EMU) and 2000 × 1125
pixel pictures on all six slides. A side-by-side review found no missing
content or material visible differences. Pixel-level rasterization differences
remain: mean absolute grayscale differences were 0.55–1.78/255, with 1.30–4.25%
of pixels differing by more than 5/255. These measurements describe this
sample and the tested renderers only.

## Licensing and publication

The MIT license in [`LICENSE`](LICENSE) applies to the original tutorial code
and fictional sample documents in this repository. It does not apply to
third-party dependencies or the separately licensed Apryse SDK and Structured
Output module. The `pypdfium2` Python wrapper is licensed under Apache-2.0 or
BSD-3-Clause; the bundled PDFium binary carries additional third-party license
notices. Pillow is MIT-CMU. See
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and the upstream terms.
That document records license metadata and notices; it is not Legal approval
or a determination that the dependency set meets any organization's policy.

Apryse SDK and Structured Output are proprietary products subject to Apryse's
license terms. A trial key is for evaluation; obtain the appropriate commercial
license for production use. The module is not redistributed here.

The repository does not include the original reference PowerPoint, downloaded
dependency binaries, or the Apryse Structured Output module.

## Official documentation

- [pypdfium2 usage, licensing, and installation](https://pypdfium2.readthedocs.io/en/stable/readme.html)
- [pypdfium2 supported platforms](https://pypdfium2.readthedocs.io/en/stable/platforms.html)
- [pypdfium2 4.30.0 wheel and release metadata](https://pypi.org/project/pypdfium2/4.30.0/)
- [PDFium upstream license](https://pdfium.googlesource.com/pdfium/+/refs/heads/main/LICENSE)
- [pypdfium2 4.30.0 bundled third-party license files](https://github.com/pypdfium2-team/pypdfium2/tree/4.30.0/LICENSES)
- [Pillow 11.3.0 license](https://github.com/python-pillow/Pillow/blob/11.3.0/LICENSE)
- [Apryse Python SDK setup](https://docs.apryse.com/core/get-started/languages/python3)
- [PDF-to-Office conversion API](https://docs.apryse.com/core/conversion/convert-to-office.md)
- [Structured Output module availability and installation](https://docs.apryse.com/core/learn-more/modules.md#structured-output-module)
- [Apryse evaluation and trial period](https://docs.apryse.com/core/learn-more/demo.md)
