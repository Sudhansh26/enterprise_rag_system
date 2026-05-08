import streamlit as st

from app.retrieval.retriever import hybrid_retriever

from app.llm.prompt_builder import build_prompt

from app.llm.generator import get_llm

from app.security.guardrails import is_allowed_query



st.title("Enterprise RAG Assistant")


query = st.text_input(
    "Ask a question"
)


role = st.selectbox(
    "Select Role",
    ["finance", "hr", "executive"]
)



if st.button("Submit"):


    if not is_allowed_query(query):

        st.error(
            "Query blocked: Out of scope."
        )

    else:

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


        st.subheader("Answer")

        st.write(response.content)


        st.subheader("Retrieved Chunks")


        for chunk in retrieved_docs:

            st.write(chunk)

            st.write("------")