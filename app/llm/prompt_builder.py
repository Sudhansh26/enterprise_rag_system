def build_prompt(query, retrieved_docs):

    context = "\n\n".join(retrieved_docs)

    prompt = f"""
You are a helpful financial assistant.

Use ONLY the provided context to answer.

Context:
{context}

Question:
{query}

Answer:
"""

    return prompt