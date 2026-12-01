import pytest

from smart_docs.document import Document, ImageDocument, TextDocument
from smart_docs.factory import DocumentFactory


def test_chooses_class_by_extension(fake_ocr):
    f = DocumentFactory(ocr=fake_ocr)
    assert isinstance(f.create("a.txt"), TextDocument)
    assert isinstance(f.create("b.PNG"), ImageDocument)
    assert isinstance(f.create("c.jpeg"), ImageDocument)


def test_image_documents_get_the_factorys_ocr(fake_ocr, image_file):
    doc = DocumentFactory(ocr=fake_ocr).create(image_file)
    assert doc.parse() == "hello from ocr"


def test_unknown_extension(fake_ocr):
    with pytest.raises(ValueError):
        DocumentFactory(ocr=fake_ocr).create("table.xlsx")


def test_new_formats_are_registered_not_hard_coded(fake_ocr, tmp_path):
    class CsvDocument(TextDocument):
        def parse(self):
            return super().parse().replace(",", " | ")

    f = DocumentFactory(ocr=fake_ocr)
    f.register(".csv", CsvDocument)
    path = tmp_path / "t.csv"
    path.write_text("a,b,c", encoding="utf-8")
    doc = f.create(path)
    assert isinstance(doc, Document)
    assert doc.parse() == "a | b | c"
