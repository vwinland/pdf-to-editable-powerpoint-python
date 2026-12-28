# Third-Party Notices and Dependency Inventory

This is a technical inventory of the dependencies resolved for the tested
environment and links to upstream license information. It is not Legal
approval, an Open Source Policy determination, or a repository license. The
repository's MIT license covers only its original tutorial materials; third-
party dependencies and Apryse products remain subject to their own terms.

## Tested binary packages

The tested host was macOS 27.3 ARM64 with CPython 3.9.6.

| Package / artifact | Version | License identifier or metadata | Authoritative source |
|---|---:|---|---|
| `pypdfium2` macOS ARM64 wheel | 4.30.0 | `(Apache-2.0 OR BSD-3-Clause) AND LicenseRef-PdfiumThirdParty` | [PyPI release](https://pypi.org/project/pypdfium2/4.30.0/), [upstream license files](https://github.com/pypdfium2-team/pypdfium2/tree/4.30.0/LICENSES) |
| Bundled PDFium binary, `libpdfium.dylib` | 126.0.6462.0 (build 6462) | `(Apache-2.0 OR BSD-3-Clause) AND LicenseRef-PdfiumThirdParty` | [PDFium license](https://pdfium.googlesource.com/pdfium/+/refs/heads/main/LICENSE), [PDFium binaries project](https://github.com/bblanchon/pdfium-binaries) |
| `Pillow` macOS ARM64 CPython wheel | 11.3.0 | `MIT-CMU` | [Pillow 11.3.0 license](https://github.com/python-pillow/Pillow/blob/11.3.0/LICENSE) |

Exact wheel artifacts selected on the tested host:

| Wheel filename | SHA-256 |
|---|---|
| `pypdfium2-4.30.0-py3-none-macosx_11_0_arm64.whl` | `4e55689f4b06e2d2406203e771f78789bd4f190731b5d57383d05cf611d829de` |
| `pillow-11.3.0-cp39-cp39-macosx_11_0_arm64.whl` | `7aee118e30a4cf54fdd873bd3a29de51e29105ab11f9aad8c32123f58c8f8081` |

The pypdfium2 wheel contains `pypdfium2_raw/libpdfium.dylib`, its PDFium
version metadata, and the notice
`pypdfium2-4.30.0.dist-info/LicenseRef-PdfiumThirdParty.txt`. The wheel also
contains Apache-2.0, BSD-3-Clause, and CC-BY-4.0 license text files. The
PDFium third-party notice identifies notices for libpng, LibTIFF, Anti-Grain
Geometry 2.3, FreeType, Little CMS, OpenJPEG, zlib, libjpeg-turbo/IJG, and
ICU/Unicode data (including nested notices). Preserve and review that exact
wheel notice for any binary redistribution; the list here does not replace it.
The AGG 2.3 license classification remains outstanding and is not represented
here as formally approved.

## Direct and resolved transitive Python packages

Versions below are the exact packages resolved by `requirements.txt` on the
tested host. PyMuPDF is not in this dependency set. pypdfium2 has no required
third-party Python runtime package; Pillow is explicitly pinned because the
renderer uses pypdfium2's PIL bitmap adapter and Pillow PNG encoding.

| Package | Version | Relationship | License identifier / metadata | Upstream license or project |
|---|---:|---|---|---|
| `pypdfium2` | 4.30.0 | Direct | `(Apache-2.0 OR BSD-3-Clause) AND LicenseRef-PdfiumThirdParty` | [pypdfium2 license files](https://github.com/pypdfium2-team/pypdfium2/tree/4.30.0/LICENSES) |
| `Pillow` | 11.3.0 | Direct; also required by python-pptx | `MIT-CMU` | [Pillow license](https://github.com/python-pillow/Pillow/blob/11.3.0/LICENSE) |
| `python-pptx` | 1.0.2 | Direct | `MIT` | [python-pptx license](https://github.com/scanny/python-pptx/blob/master/LICENSE) |
| `apryse-sdk` | 12.3.0 | Direct | Proprietary / commercial; no SPDX identifier asserted | [Apryse Python SDK](https://docs.apryse.com/core/get-started/languages/python3), [trial terms](https://docs.apryse.com/core/learn-more/demo) |
| `python-dotenv` | 1.1.1 | Direct | `BSD-3-Clause` | [python-dotenv license](https://github.com/theskumar/python-dotenv/blob/main/LICENSE) |
| `pytest` | 8.3.5 | Direct | `MIT` | [pytest license](https://github.com/pytest-dev/pytest/blob/main/LICENSE) |
| `exceptiongroup` | 1.3.2 | Transitive (pytest, Python <3.11) | `MIT`; copied Python standard-library portions carry `PSF-2.0` | [exceptiongroup 1.3.2 license](https://github.com/agronholm/exceptiongroup/blob/1.3.2/LICENSE) |
| `iniconfig` | 2.1.0 | Transitive (pytest) | `MIT` | [iniconfig license](https://github.com/pytest-dev/iniconfig/blob/main/LICENSE) |
| `lxml` | 6.2.1 | Transitive (python-pptx) | `BSD-3-Clause` | [lxml license notices](https://github.com/lxml/lxml/blob/master/LICENSES.txt) |
| `packaging` | 26.3 | Transitive (pytest) | `Apache-2.0 OR BSD-2-Clause` | [packaging license](https://github.com/pypa/packaging/blob/main/LICENSE) |
| `pluggy` | 1.6.0 | Transitive (pytest) | `MIT` | [pluggy license](https://github.com/pytest-dev/pluggy/blob/main/LICENSE) |
| `tomli` | 2.5.0 | Transitive (pytest, Python <3.11) | `MIT` | [tomli license](https://github.com/hukkin/tomli/blob/master/LICENSE) |
| `typing_extensions` | 4.16.0 | Transitive (python-pptx) | `PSF-2.0` | [typing_extensions license](https://github.com/python/typing_extensions/blob/main/LICENSE) |
| `XlsxWriter` | 3.3.7 | Transitive (python-pptx) | `BSD-2-Clause` | [XlsxWriter license](https://github.com/jmcnamara/XlsxWriter/blob/main/LICENSE.txt) |

`lxml` wheels can include native libxml2/libxslt components; consult its
bundled `LICENSES.txt`. Binary builds of Pillow may also bundle codec
libraries. Their wheel license files and build notices should be reviewed
separately if those binary wheels are redistributed.

## Review notes

- The MIT license for the original tutorial materials does not relicense any
  third-party components contained in the dependencies or samples.
- Apryse SDK and Structured Output remain proprietary and are not redistributed
  in this repository. A trial key is for evaluation.
- The pypdfium2 wrapper/PDFium license expression includes a wheel-specific
  `LicenseRef-PdfiumThirdParty`; this inventory does not replace its bundled
  text or assess whether the combined dependency set meets any organization's
  policy.
- The AGG 2.3 classification has not been represented as approved.
- No dependency has received Legal approval through this document.
