from sentence_transformers import CrossEncoder


reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)



def rerank_results(query, retrieved_chunks, top_k=3):

    pairs = [
        [query, chunk]
        for chunk in retrieved_chunks
    ]


    scores = reranker_model.predict(pairs)


    scored_chunks = list(
        zip(retrieved_chunks, scores)
    )


    ranked_chunks = sorted(
        scored_chunks,
        key=lambda x: x[1],
        reverse=True
    )


    final_chunks = [
        chunk
        for chunk, score in ranked_chunks[:top_k]
    ]


    return final_chunks