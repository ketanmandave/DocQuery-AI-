import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from app.embeddings import EmbeddingManager
from app.vector_store import VectorStoreManager
from app.retriever import RAGRetrieval


load_dotenv()


class RAGSystem:

    def __init__(self):

        # Embeddings
        self.embedding_manager = EmbeddingManager()

        # Existing Chroma DB
        self.vector_store = VectorStoreManager()

        # Retriever
        self.retriever = RAGRetrieval(
            self.embedding_manager,
            self.vector_store
        )

        # LLM
        api_key = os.getenv("GROQ_API_KEY")
        self.llm = None
        if api_key:
            self.llm = ChatGroq(
                api_key=api_key,
                model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
                temperature=0.2,
                timeout=45,
                max_retries=2,
            )
        else:
            print(
                "Warning: GROQ_API_KEY is not configured. "
                "Uploads and retrieval remain available, but answers are disabled."
            )


    def ask(self, query: str):

        if self.llm is None:
            raise RuntimeError(
                "GROQ_API_KEY is not configured in the service environment."
            )

        documents = self.retriever.retrieve(
            query=query,
            top_k=3
        )

        if not documents:

            return {
                "answer":
                "I could not find relevant information "
                "in the provided documents.",
                "sources": []
            }


        context = "\n\n".join(
            doc["document"]
            for doc in documents
        )


        prompt = f"""
You are a RAG assistant.

Answer the question using ONLY the provided context.

If the answer is not available in the context,
say that the answer could not be found.

Context:
{context}

Question:
{query}

Answer:
"""


        response = self.llm.invoke(prompt)


        return {
            "answer": response.content,

            "sources": [
                {
                    "rank": doc["rank"],
                    "metadata": doc["metadata"],
                    "similarity_score":
                        doc["similarity_score"]
                }
                for doc in documents
            ]
        }
