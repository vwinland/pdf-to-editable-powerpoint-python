# Third-Party Licenses and Notices

The project dependencies below retain their own licenses. Versions correspond
to the pins in `requirements.txt`; the table distinguishes direct dependencies
from their resolved transitive dependencies.

## Python dependencies

| Package | Version | Relationship | License | Upstream license or project |
|---|---:|---|---|---|
| `pypdfium2` | 4.30.0 | Direct | `(Apache-2.0 OR BSD-3-Clause) AND LicenseRef-PdfiumThirdParty` | [License files](https://github.com/pypdfium2-team/pypdfium2/tree/4.30.0/LICENSES), [PyPI release](https://pypi.org/project/pypdfium2/4.30.0/) |
| `Pillow` | 11.3.0 | Direct | `MIT-CMU` | [License](https://github.com/python-pillow/Pillow/blob/11.3.0/LICENSE) |
| `python-pptx` | 1.0.2 | Direct | `MIT` | [License](https://github.com/scanny/python-pptx/blob/master/LICENSE) |
| `apryse-sdk` | 12.3.0 | Direct | Proprietary / commercial | [SDK documentation](https://docs.apryse.com/core/get-started/languages/python3), [trial terms](https://docs.apryse.com/core/learn-more/demo) |
| `python-dotenv` | 1.1.1 | Direct | `BSD-3-Clause` | [License](https://github.com/theskumar/python-dotenv/blob/main/LICENSE) |
| `pytest` | 8.3.5 | Direct | `MIT` | [License](https://github.com/pytest-dev/pytest/blob/main/LICENSE) |
| `exceptiongroup` | 1.3.2 | Transitive (`pytest`, Python <3.11) | `MIT`; copied standard-library portions use `PSF-2.0` | [License](https://github.com/agronholm/exceptiongroup/blob/1.3.2/LICENSE) |
| `iniconfig` | 2.1.0 | Transitive (`pytest`) | `MIT` | [License](https://github.com/pytest-dev/iniconfig/blob/main/LICENSE) |
| `lxml` | 6.2.1 | Transitive (`python-pptx`) | `BSD-3-Clause` | [License notices](https://github.com/lxml/lxml/blob/master/LICENSES.txt) |
| `packaging` | 26.3 | Transitive (`pytest`) | `Apache-2.0 OR BSD-2-Clause` | [License](https://github.com/pypa/packaging/blob/main/LICENSE) |
| `pluggy` | 1.6.0 | Transitive (`pytest`) | `MIT` | [License](https://github.com/pytest-dev/pluggy/blob/main/LICENSE) |
| `tomli` | 2.5.0 | Transitive (`pytest`, Python <3.11) | `MIT` | [License](https://github.com/hukkin/tomli/blob/master/LICENSE) |
| `typing_extensions` | 4.16.0 | Transitive (`python-pptx`) | `PSF-2.0` | [License](https://github.com/python/typing_extensions/blob/main/LICENSE) |
| `XlsxWriter` | 3.3.7 | Transitive (`python-pptx`) | `BSD-2-Clause` | [License](https://github.com/jmcnamara/XlsxWriter/blob/main/LICENSE.txt) |

`apryse-sdk` is a proprietary package. The repository does not redistribute
the SDK or the separately downloaded Structured Output module.

## Native and bundled components

The macOS ARM64 `pypdfium2` 4.30.0 wheel bundles PDFium 126.0.6462.0 (build
6462). PDFium uses the license expression shown for `pypdfium2` above and
includes additional notices for libpng, LibTIFF, Anti-Grain Geometry (AGG),
FreeType, Little CMS, OpenJPEG, zlib, libjpeg-turbo/IJG, and ICU/Unicode data.
See the [PDFium license](https://pdfium.googlesource.com/pdfium/+/refs/heads/main/LICENSE)
and the [pypdfium2 wheel license files](https://github.com/pypdfium2-team/pypdfium2/tree/4.30.0/LICENSES);
the exact wheel includes its complete third-party notice text.

Binary builds of Pillow and other dependencies may include additional native
components. Consult the license and notice files distributed with the
corresponding package when redistributing those binaries.
