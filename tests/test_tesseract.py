"""Integration test with the real Tesseract. Runs in Docker and in CI; skipped if tesseract is not installed."""

import shutil
from pathlib import Path

import pytest

from smart_docs.ocr import OcrEngine, TesseractAdapter

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "hello.png"

pytestmark = pytest.mark.skipif(shutil.which("tesseract") is None, reason="tesseract is not installed")


def test_adapter_is_an_ocr_engine():
    engine: OcrEngine = TesseractAdapter()
    assert hasattr(engine, "extract_text")


def test_reads_text_from_image():
    text = TesseractAdapter(lang="eng").extract_text(SAMPLE)
    assert "Design Patterns" in text
