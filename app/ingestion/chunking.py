from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(documents)


    for chunk in chunks:

        source = chunk.metadata.get(
            "source_file",
            ""
        ).lower()


        if "finance" in source:

            chunk.metadata["department"] = "finance"


        elif "hr" in source:

            chunk.metadata["department"] = "hr"


        elif "engineering" in source:

            chunk.metadata["department"] = "engineering"


        elif "stock" in source:

            chunk.metadata["department"] = "stock_market"


        else:

            chunk.metadata["department"] = "general"


    return chunks