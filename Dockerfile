FROM python:3.12-slim

# Tesseract with English and Ukrainian language data
RUN apt-get update \
    && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-eng tesseract-ocr-ukr \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY . .

ENV SMART_DOCS_CACHE=/data/cache.sqlite3
VOLUME ["/data"]
ENTRYPOINT ["python", "-m", "smart_docs"]
CMD ["samples/hello.png", "samples/notes.txt"]
