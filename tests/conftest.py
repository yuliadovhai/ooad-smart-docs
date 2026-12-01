from pathlib import Path

import pytest


class FakeOcr:
    """Counts calls instead of running Tesseract."""

    def __init__(self, text="hello from ocr"):
        self.text = text
        self.calls = 0

    def extract_text(self, path: Path) -> str:
        self.calls += 1
        return self.text


@pytest.fixture
def fake_ocr():
    return FakeOcr()


@pytest.fixture
def text_file(tmp_path):
    f = tmp_path / "notes.txt"
    f.write_text("  Meeting at 10:00  \n", encoding="utf-8")
    return f


@pytest.fixture
def image_file(tmp_path):
    f = tmp_path / "scan.png"
    f.write_bytes(b"not really a png")
    return f
