from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq
import os


def create_rag_chain(retriever):

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=os.getenv("groq_api_key")  # NEVER hardcode
    )

    prompt = ChatPromptTemplate.from_template("""
    Answer the question strictly using the context below.

    Context:
    {context}

    Question:
    {question}

    If answer is not found, say "I don't know."
    """)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
    )

    return rag_chain