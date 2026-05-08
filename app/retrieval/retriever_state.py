from app.ingestion.loaders import load_pdfs

docs = load_pdfs("data")

from app.ingestion.chunking import chunk_documents

from app.retrieval.hybrid_search import (
    create_bm25_index
)



docs = load_pdfs("data")


chunks = chunk_documents(docs)


bm25, chunk_texts = create_bm25_index(
    chunks
)