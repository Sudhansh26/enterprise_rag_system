from app.retrieval.retriever import hybrid_retriever

from app.llm.prompt_builder import build_prompt
from app.llm.generator import get_llm

from app.security.guardrails import is_allowed_query


query = input("Enter your query: ")

role = input(
    "Enter role (finance/hr/engineering/stock_market): "
)


if not is_allowed_query(query):

    print(
        "Query blocked: Out of scope."
    )

    exit()


retrieved_docs = hybrid_retriever(
    query,
    user_role=role
)


prompt = build_prompt(
    query,
    retrieved_docs
)


llm = get_llm()


response = llm.invoke(prompt)


print("\nANSWER:\n")

print(response.content)