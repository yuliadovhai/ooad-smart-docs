"""Adapter: the rest of the code talks to OcrEngine; Tesseract has a different interface."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol


class OcrEngine(Protocol):
    def extract_text(self, path: Path) -> str: ...


class TesseractAdapter:
    """Adapts pytesseract to ``OcrEngine.extract_text(path)``.

    pytesseract wants a PIL ``Image`` and a language string: ``pytesseract.image_to_string(image, lang=...)``.
    TODO: implement extract_text (open the file with PIL, call pytesseract, strip the result).
    """

    def __init__(self, lang: str = "eng+ukr"):
        self.lang = lang

    def extract_text(self, path: Path) -> str:
        raise NotImplementedError
