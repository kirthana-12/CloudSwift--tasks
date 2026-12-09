# Day 06 - Document Chunking for RAG

Extracts text page by page from PDF documents and splits it into overlapping chunks using Python and `pypdf`. Each chunk contains filename and page number metadata.

## How to run

```bash
pip install -r requirements.txt
```

Run the ingestion script:

```bash
python ingestion.py
```

## Chunking Configuration

- **Chunk Size:** 500 characters
- **Chunk Overlap:** 100 characters

## Sample PDF Documents

1. CloudSwift Server Restart Procedure
2. CloudSwift VPN Access Setup
3. CloudSwift Incident Escalation Process

## Sample output

```text
DOCUMENT CHUNKING RESULTS
==================================================

File: CloudSwift_Incident_Escalation_Process.pdf
Total Pages: 2
Total Chunks: 8
Average Chunk Length: 421.88 chars

File: CloudSwift_Server_Restart_Procedure.pdf
Total Pages: 2
Total Chunks: 8
Average Chunk Length: 373.88 chars

File: CloudSwift_VPN_Access_Setup.pdf
Total Pages: 2
Total Chunks: 7
Average Chunk Length: 404.43 chars

OVERALL STATISTICS
==================================================
Total Files: 3
Total Pages: 6
Total Chunks: 23
Average Chunk Length: 399.87 chars

SAMPLE CHUNKS
==================================================

Chunk 1 (Length: 468 chars)
Metadata: {'filename': 'CloudSwift_Incident_Escalation_Process.pdf', 'page_number': 1}

Text: CloudSwift Operations...
```

## Features

- PDF text extraction using `pypdf`.
- Page-by-page text extraction.
- Sentence-aware text chunking.
- Overlapping chunks to preserve context.
- Metadata attached to every chunk.
- Chunk statistics and sample previews.