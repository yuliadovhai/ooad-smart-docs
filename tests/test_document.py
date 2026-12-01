import time

import pytest

from smart_docs.document import (
    CachedDocument,
    Document,
    DocumentDecorator,
    ImageDocument,
    SqliteCache,
    TextDocument,
    TimedDocument,
)


def test_text_document(text_file):
    assert TextDocument(text_file).parse() == "Meeting at 10:00"


def test_image_document_uses_ocr(image_file, fake_ocr):
    assert ImageDocument(image_file, fake_ocr).parse() == "hello from ocr"
    assert fake_ocr.calls == 1


def test_decorators_are_documents(text_file):
    doc = TimedDocument(TextDocument(text_file))
    assert isinstance(doc, Document)
    assert isinstance(doc, DocumentDecorator)
    assert doc.key == TextDocument(text_file).key


def test_timed_document_measures(text_file):
    class Slow(TextDocument):
        def parse(self):
            time.sleep(0.05)
            return super().parse()

    doc = TimedDocument(Slow(text_file))
    assert doc.last_duration is None
    assert doc.parse() == "Meeting at 10:00"
    assert doc.last_duration >= 0.05


def test_cached_document_parses_once(image_file, fake_ocr):
    cache = SqliteCache()
    first = CachedDocument(ImageDocument(image_file, fake_ocr), cache)
    second = CachedDocument(ImageDocument(image_file, fake_ocr), cache)
    assert first.parse() == "hello from ocr"
    assert first.hit is False
    assert second.parse() == "hello from ocr"
    assert second.hit is True
    assert fake_ocr.calls == 1


def test_cache_survives_restart(tmp_path, image_file, fake_ocr):
    db = tmp_path / "cache.sqlite3"
    cache = SqliteCache(db)
    CachedDocument(ImageDocument(image_file, fake_ocr), cache).parse()
    cache.close()

    cache = SqliteCache(db)
    doc = CachedDocument(ImageDocument(image_file, fake_ocr), cache)
    doc.parse()
    assert doc.hit is True
    assert fake_ocr.calls == 1


def test_changed_file_is_parsed_again(text_file):
    cache = SqliteCache()
    assert CachedDocument(TextDocument(text_file), cache).parse() == "Meeting at 10:00"
    text_file.write_text("Meeting moved to 12:00, room 308", encoding="utf-8")
    doc = CachedDocument(TextDocument(text_file), cache)
    assert doc.parse() == "Meeting moved to 12:00, room 308"
    assert doc.hit is False


def test_decorators_stack(image_file, fake_ocr):
    timed = TimedDocument(ImageDocument(image_file, fake_ocr))
    doc = CachedDocument(timed, SqliteCache())
    assert doc.parse() == "hello from ocr"
    assert timed.last_duration is not None


def test_document_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Document()
