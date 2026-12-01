"""python -m smart_docs FILE [FILE...] -- prints the text of each file, with timing and cache info."""

from __future__ import annotations

import os
import sys

from smart_docs.document import CachedDocument, SqliteCache, TimedDocument
from smart_docs.factory import DocumentFactory


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    cache = SqliteCache(os.environ.get("SMART_DOCS_CACHE", "cache.sqlite3"))
    factory = DocumentFactory()
    for name in argv:
        timed = TimedDocument(factory.create(name))
        doc = CachedDocument(timed, cache)
        text = doc.parse()
        source = "cache" if doc.hit else f"parsed in {timed.last_duration:.2f}s"
        print(f"=== {name} ({source})\n{text}\n")
    cache.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
