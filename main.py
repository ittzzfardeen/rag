from loader import load_documents
from embedding import get_embedding_model
from vector_store import create_vectorstore,load_vectorstore
from retriver import get_retriever
from chain import create_rag_chain
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key=os.getenv('groq_api_key')
documents = load_documents()
embedding_model = get_embedding_model()
vectorstore = create_vectorstore(documents, embedding_model)
retriever = get_retriever(vectorstore)
rag_chain = create_rag_chain(retriever)
response = rag_chain.invoke(
    "What is stock market and how to invest in it? Give link also."
)

print(response.content)

