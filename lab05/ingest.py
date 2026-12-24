"""Lab 5, Steps 1 and 2: load, split, embed and store the clinic documents.

    python ingest.py               500-character chunks
    python ingest.py --size 250    another chunk size (the tuning task)
"""
import argparse
import sys
from pathlib import Path

import chromadb

HERE = Path(__file__).parent
DOCS = HERE / "docs"
DB = HERE / "db"
COLLECTION = "clinic"


def split(text, size=500, overlap=100):
    """Cut text into chunks. Each chunk repeats the end of the one before it."""
    if not 0 <= overlap < size:
        raise ValueError("overlap must be at least 0 and smaller than size")
    text = text.strip()
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break  # this chunk reached the end of the text
        start += size - overlap
    return chunks


def load_chunks(size, overlap):
    """Read every .md and .txt file and keep the source name with each chunk."""
    chunks = []
    for path in sorted(DOCS.glob("*")):
        if path.suffix.lower() not in (".md", ".txt"):
            continue
        pieces = split(path.read_text(encoding="utf-8"), size, overlap)
        print(f"{path.name}: {len(pieces)} chunks")
        chunks += [{"source": path.name, "text": piece} for piece in pieces]
    return chunks


def store(chunks):
    """Embed the chunks and store them, replacing anything stored before."""
    client = chromadb.PersistentClient(path=str(DB))
    # Start empty. Otherwise old chunks from another chunk size would stay behind.
    if COLLECTION in [getattr(c, "name", c) for c in client.list_collections()]:
        client.delete_collection(COLLECTION)
    col = client.get_or_create_collection(COLLECTION)
    col.upsert(
        ids=[f"{c['source']}-{i}" for i, c in enumerate(chunks)],
        documents=[c["text"] for c in chunks],  # Chroma embeds these for us
        metadatas=[{"source": c["source"]} for c in chunks],
    )
    print(col.count(), "chunks stored")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--size", type=int, default=500)
    p.add_argument("--overlap", type=int, default=100)
    args = p.parse_args()

    found = load_chunks(args.size, args.overlap)
    if not found:
        sys.exit("No .md or .txt files with text were found in docs/.")
    store(found)
