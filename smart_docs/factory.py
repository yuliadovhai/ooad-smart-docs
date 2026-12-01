"""Factory: choose the Document class by file extension. New formats are registered, not hard-coded."""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from smart_docs.document import Document
from smart_docs.ocr import OcrEngine

Creator = Callable[[Path], Document]


class DocumentFactory:
    """.txt/.md -> TextDocument; .png/.jpg/.jpeg/.tif/.tiff -> ImageDocument with the factory's OCR
    (TesseractAdapter if none is given); anything else -> ValueError.

    TODO: implement. Use a registry (extension -> creator) instead of an if/elif chain.
    """

    def __init__(self, ocr: OcrEngine | None = None):
        raise NotImplementedError

    def register(self, extension: str, creator: Creator) -> None:
        raise NotImplementedError

    def create(self, path: str | Path) -> Document:
        raise NotImplementedError
