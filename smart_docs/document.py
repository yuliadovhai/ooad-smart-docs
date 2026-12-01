"""Documents and the GoF Decorator pattern over them."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from smart_docs.ocr import OcrEngine


class Document(ABC):
    @property
    @abstractmethod
    def key(self) -> str:
        """A string that identifies this document's content (used as the cache key)."""

    @abstractmethod
    def parse(self) -> str:
        """Return the text of the document."""


class FileDocument(Document, ABC):
    def __init__(self, path: str | Path):
        self.path = Path(path)

    @property
    def key(self) -> str:
        stat = self.path.stat()
        return f"{self.path.resolve()}:{stat.st_mtime_ns}:{stat.st_size}"


class TextDocument(FileDocument):
    def parse(self) -> str:
        return self.path.read_text(encoding="utf-8").strip()


class ImageDocument(FileDocument):
    """An image whose text is read by OCR (slow: this is what the decorators are for)."""

    def __init__(self, path: str | Path, ocr: OcrEngine):
        super().__init__(path)
        self.ocr = ocr

    def parse(self) -> str:
        return self.ocr.extract_text(self.path)


class DocumentDecorator(Document):
    """Base decorator: forwards everything to the wrapped document. TODO: implement."""

    def __init__(self, document: Document):
        raise NotImplementedError


class TimedDocument(DocumentDecorator):
    """Measures how long parse() takes; keeps it in ``last_duration`` (seconds, None before the first call).

    TODO: implement.
    """


class SqliteCache:
    """A key -> text cache in SQLite (":memory:" by default, or a file that survives restarts).

    TODO: implement get(key) -> str | None, put(key, text), close().
    """

    def __init__(self, path: str | Path = ":memory:"):
        raise NotImplementedError

    def get(self, key: str) -> str | None:
        raise NotImplementedError

    def put(self, key: str, text: str) -> None:
        raise NotImplementedError

    def close(self) -> None:
        raise NotImplementedError


class CachedDocument(DocumentDecorator):
    """Looks in the cache first (by ``key``); parses and stores only on a miss.

    After parse(), ``hit`` is True if the text came from the cache, False if it was parsed.
    TODO: implement.
    """

    def __init__(self, document: Document, cache: SqliteCache):
        raise NotImplementedError
