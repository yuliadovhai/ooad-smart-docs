"""Adapter: the rest of the code talks to OcrEngine; Tesseract has a different interface."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

import pytesseract
from PIL import Image


class OcrEngine(Protocol):
    def extract_text(self, path: Path) -> str: ...


class TesseractAdapter:
    """Adapts pytesseract to ``OcrEngine.extract_text(path)``.

    pytesseract wants a PIL ``Image`` and a language string: ``pytesseract.image_to_string(image, lang=...)``.
    """

    def __init__(self, lang: str = "eng+ukr"):
        self.lang = lang

    def extract_text(self, path: Path) -> str:
        with Image.open(path) as image:
            return pytesseract.image_to_string(image, lang=self.lang).strip()
