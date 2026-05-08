import os

from langchain_community.document_loaders import PyPDFLoader


def load_pdfs(data_folder):

    all_docs = []

    for file in os.listdir(data_folder):

        if file.endswith(".pdf"):

            file_path = os.path.join(
                data_folder,
                file
            )

            loader = PyPDFLoader(file_path)

            docs = loader.load()


            for doc in docs:

                doc.metadata["source_file"] = file

            all_docs.extend(docs)

    return all_docs