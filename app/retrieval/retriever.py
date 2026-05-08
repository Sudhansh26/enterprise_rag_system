from app.retrieval.reranker import rerank_results

from app.retrieval.retriever_state import (
    bm25,
    chunk_texts
)

from app.retrieval.hybrid_search import (
    bm25_search,
    vector_search
)



def hybrid_retriever(query, user_role):


    # BM25 Retrieval
    bm25_results = bm25_search(
        query,
        bm25,
        chunk_texts
    )


    # Vector Retrieval
    vector_results = vector_search(
        query,
        department=user_role
    )


    # Combine Results
    combined_results = []


    for result in bm25_results:
        combined_results.append(result)


    for doc in vector_results:
        combined_results.append(doc.page_content)


    # Remove duplicates while preserving order
    unique_results = list(dict.fromkeys(combined_results))


    # Reranking
    reranked_results = rerank_results(
        query,
        unique_results
    )


    return reranked_results