from io import BytesIO
from pathlib import Path

import pypdfium2 as pdfium
import pytest
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from apryse_pdf_to_pptx import convert_pdf_to_editable_pptx
from pdf_to_image_pptx import convert_pdf_to_image_pptx


SAMPLE_PDF = (
    Path(__file__).resolve().parents[1]
    / "samples"
    / "floppy_disk_solutions_accessibility.pdf"
)


def test_each_pdf_page_becomes_one_full_slide_picture(tmp_path: Path) -> None:
    output = tmp_path / "result.pptx"

    convert_pdf_to_image_pptx(SAMPLE_PDF, output, dpi=72)

    presentation = Presentation(output)
    assert len(presentation.slides) == 6
    assert (presentation.slide_width, presentation.slide_height) == (
        12191999,
        6859714,
    )
    document = pdfium.PdfDocument(SAMPLE_PDF)
    try:
        for page_number, slide in enumerate(presentation.slides):
            assert len(slide.shapes) == 1
            picture = slide.shapes[0]
            assert picture.shape_type == MSO_SHAPE_TYPE.PICTURE
            assert picture.left == 0
            assert picture.top == 0
            assert picture.width == presentation.slide_width
            assert picture.height == presentation.slide_height
            assert not picture.has_text_frame
            assert not picture.has_table
            assert not picture.has_chart

            page = document[page_number]
            try:
                bitmap = page.render(
                    scale=1,
                    rotation=0,
                    fill_color=(255, 255, 255, 255),
                )
                try:
                    image = bitmap.to_pil()
                    try:
                        with BytesIO() as expected_png:
                            image.save(expected_png, format="PNG")
                            assert picture.image.blob == expected_png.getvalue()
                    finally:
                        image.close()
                finally:
                    bitmap.close()
            finally:
                page.close()
    finally:
        document.close()


def test_rejects_mixed_page_aspect_ratios(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    class FakePage:
        def __init__(self, size: tuple[int, int]) -> None:
            self.size = size

        def get_size(self) -> tuple[int, int]:
            return self.size

        def close(self) -> None:
            pass

    class FakeDocument:
        def __init__(self, _: Path) -> None:
            self.pages = [FakePage((720, 405)), FakePage((600, 800))]

        def __len__(self) -> int:
            return len(self.pages)

        def __getitem__(self, index: int) -> FakePage:
            return self.pages[index]

        def close(self) -> None:
            pass

    monkeypatch.setattr("pdf_to_image_pptx.pdfium.PdfDocument", FakeDocument)

    with pytest.raises(ValueError, match="different aspect ratio"):
        convert_pdf_to_image_pptx(SAMPLE_PDF, tmp_path / "result.pptx")


def test_rejects_non_positive_dpi(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="positive"):
        convert_pdf_to_image_pptx(
            SAMPLE_PDF, tmp_path / "result.pptx", dpi=0
        )


def test_image_slide_picture_can_be_moved_and_saved(tmp_path: Path) -> None:
    output = tmp_path / "result.pptx"
    edited = tmp_path / "edited.pptx"
    convert_pdf_to_image_pptx(SAMPLE_PDF, output)

    presentation = Presentation(output)
    picture = presentation.slides[0].shapes[0]
    assert picture.image.size == (2000, 1125)
    original_left = picture.left
    picture.left += 100
    presentation.save(edited)

    reopened = Presentation(edited)
    assert reopened.slides[0].shapes[0].left == original_left + 100


def test_apryse_runner_requires_process_license_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("apryse_pdf_to_pptx.load_dotenv", lambda *args, **kwargs: False)
    monkeypatch.delenv("APRYSE_SDK_LICENSE_KEY", raising=False)
    monkeypatch.delenv("APRYSE_LICENSE_KEY", raising=False)

    with pytest.raises(RuntimeError, match="APRYSE_SDK_LICENSE_KEY"):
        convert_pdf_to_editable_pptx(
            tmp_path / "source.pdf", tmp_path / "result.pptx"
        )
