import re
from pathlib import Path
from pypdf import PdfReader

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

PDF_FOLDER = Path(__file__).parent / "pdfs"

def clean_and_split_sentences(text: str) -> list[str]:

    text = re.sub(
        r"(?:Page\s*\d+\s*)?CloudSwift Operations \| Internal training sample(?:\s*Page\s*\d+)?",
        "",
        text,
    )

    text = re.sub(r"(?m)^\s*(\d+)\.\s+", r"\1__NUMDOT__ ", text)

    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []

    raw_sentences = re.split(r"(?<=[.!?])\s+", text)
    return [
        s.replace("__NUMDOT__", ".").strip()
        for s in raw_sentences
        if s.strip()
    ]

def split_into_chunks(text: str) -> list[str]:
    sentences = clean_and_split_sentences(text)

    chunks = []
    current = []

    for sentence in sentences:
        current_text = " ".join(current)

        if current and len(current_text) + len(sentence) + 1 > CHUNK_SIZE:
            chunks.append(current_text)
            overlap = []
            length = 0

            for previous in reversed(current):
                extra = len(previous) + (1 if overlap else 0)
                if length + extra > CHUNK_OVERLAP:
                    break
                overlap.insert(0, previous)
                length += extra

            if not overlap and len(current) > 1 and len(current[-1]) <= CHUNK_SIZE // 2:
                overlap = [current[-1]]

            current = overlap

        current.append(sentence)

    if current:
        chunks.append(" ".join(current))

    return chunks

def process_pdf(pdf_path: Path) -> tuple[int, list[dict]]:
    reader = PdfReader(pdf_path)
    all_chunks = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if not text.strip():
            continue

        for chunk in split_into_chunks(text):
            all_chunks.append({
                "text": chunk,
                "metadata": {
                    "filename": pdf_path.name,
                    "page_number": page_number,
                },
            })

    return len(reader.pages), all_chunks

def get_sample_chunks(all_chunks: list[dict], limit: int = 3) -> list[dict]:
    """Pick 1 sample chunk from each file first, then fill up to `limit` if needed."""
    samples = []
    seen_files = set()

    for chunk in all_chunks:
        fname = chunk["metadata"]["filename"]
        if fname not in seen_files:
            samples.append(chunk)
            seen_files.add(fname)
        if len(samples) == limit:
            return samples

    for chunk in all_chunks:
        if chunk not in samples:
            samples.append(chunk)
        if len(samples) == limit:
            break

    return samples

def main() -> None:
    pdf_files = sorted(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in: {PDF_FOLDER.resolve()}")
        return

    total_pages = 0
    total_chunks = 0
    all_chunks = []

    print("\nDOCUMENT CHUNKING RESULTS")
    print("=" * 50)

    for pdf_path in pdf_files:
        pages, chunks = process_pdf(pdf_path)
        count = len(chunks)
        average = sum(len(c["text"]) for c in chunks) / count if count else 0

        total_pages += pages
        total_chunks += count
        all_chunks.extend(chunks)

        print(f"\nFile: {pdf_path.name}")
        print(f"Total Pages: {pages}")
        print(f"Total Chunks: {count}")
        print(f"Average Chunk Length: {average:.2f} chars")

    overall_average = (
        sum(len(c["text"]) for c in all_chunks) / total_chunks
        if total_chunks else 0
    )

    print("\nOVERALL STATISTICS")
    print("=" * 50)
    print(f"Total Files: {len(pdf_files)}")
    print(f"Total Pages: {total_pages}")
    print(f"Total Chunks: {total_chunks}")
    print(f"Average Chunk Length: {overall_average:.2f} chars")

    print("\nSAMPLE CHUNKS")
    print("=" * 50)
    for i, chunk in enumerate(get_sample_chunks(all_chunks, limit=3), start=1):
        print(f"\nChunk {i} (Length: {len(chunk['text'])} chars)")
        print(f"Metadata: {chunk['metadata']}")
        print(f"Text: {chunk['text']}")

if __name__ == "__main__":
    main()