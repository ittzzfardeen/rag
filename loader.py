

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    DirectoryLoader,
)



def load_documents():
    pdf_loader = DirectoryLoader(
        "/Users/fardeenkhan/coding/RAG/pipeline/data",
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
    )

    docx_loader = DirectoryLoader(
        "/Users/fardeenkhan/coding/RAG/pipeline/data",
        glob="**/*.docx",
        loader_cls=Docx2txtLoader,
    )

    pdf_docs = pdf_loader.load()
    docx_docs = docx_loader.load()

    documents = pdf_docs + docx_docs

    print(f"✅ Loaded {len(documents)} documents")
    return documents
k=load_documents()
print(len(k))