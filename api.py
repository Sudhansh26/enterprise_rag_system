from fastapi import FastAPI

from pydantic import BaseModel

from app.retrieval.retriever import hybrid_retriever

from app.llm.prompt_builder import build_prompt

from app.llm.generator import get_llm

from app.security.guardrails import is_allowed_query

from app.monitoring.evals import evaluate_rag



app = FastAPI()



class QueryRequest(BaseModel):

    query: str

    role: str



@app.get("/")
def home():

    return {
        "message": "Enterprise RAG API Running"
    }



@app.post("/ask")
def ask_question(request: QueryRequest):


    query = request.query

    role = request.role


    # Guardrails check
    if not is_allowed_query(query):

        return {
            "error": "Query blocked"
        }


    # Retrieve documents
    retrieved_docs = hybrid_retriever(
        query,
        user_role=role
    )


    # Build prompt
    prompt = build_prompt(
        query,
        retrieved_docs
    )


    # Load LLM
    llm = get_llm()


    # Generate response
    response = llm.invoke(prompt)


    # # Evaluate response
    # evaluation = evaluate_rag(
    #     query,
    #     response.content,
    #     retrieved_docs
    # )


    # Final API response
    return {

        "query": query,

        "role": role,

        "answer": response.content,

        "retrieved_docs": retrieved_docs,

        # "evaluation": str(evaluation)
    }