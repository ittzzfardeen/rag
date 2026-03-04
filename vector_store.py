from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

PERSIST_DIR = "./chroma_db"

def create_vectorstore(documents, embedding_model):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    split_docs = text_splitter.split_documents(documents)

    vectorstore = Chroma.from_documents(
        documents=split_docs,
        embedding=embedding_model,
        persist_directory=PERSIST_DIR
    )

    vectorstore.persist()
    return vectorstore


def load_vectorstore(embedding_model):
    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embedding_model
    )