from rank_bm25 import BM25Okapi

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma



def create_bm25_index(chunks):

    chunk_texts = [
        doc.page_content for doc in chunks
    ]

    tokenized_chunks = [
        text.split() for text in chunk_texts
    ]

    bm25 = BM25Okapi(tokenized_chunks)

    return bm25, chunk_texts



def bm25_search(query, bm25, chunk_texts, top_k=3):

    tokenized_query = query.split()

    results = bm25.get_top_n(
        tokenized_query,
        chunk_texts,
        n=top_k
    )

    return results



def vector_search(
    query,
    department,
    top_k=3
):

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding_model
    )

    results = vector_store.similarity_search(
        query,
        k=top_k,

        filter={
            "department": department
        }
    )

    return results