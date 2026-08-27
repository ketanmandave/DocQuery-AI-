import re

from sklearn.metrics.pairwise import cosine_similarity

class RAGRetrieval:
    def __init__(self, embedding_manager, vector_store):
        self.embedding_manager = embedding_manager
        self.vector_store = vector_store

    def retrieve(self, query, top_k=5, score_threshold=0.20):
        """
        Retrieve the most relevant documents from the vector database.

        Parameters:
        -----------
        query : str
            User's question.

        top_k : int
            Maximum number of documents to retrieve.

        score_threshold : float
            Minimum similarity score required to keep a document.
            Range:
                0.0 -> keep all results
                1.0 -> only perfect matches

        Returns:
        --------
        List[dict]
            List of retrieved documents along with metadata,
            similarity score, distance, and rank.
        """

        # --------------------------------------------------------
        # Step 1: Convert the user's query into an embedding vector
        # --------------------------------------------------------

        # Normalizing whitespace and capitalization makes equivalent questions
        # (for example "What is OOPS?" and "what is oops?") use the same query.
        normalized_query = re.sub(r"\s+", " ", query).strip().casefold()
        if not normalized_query:
            return []

        query_embedding = self.embedding_manager.generate_embedding(
            [normalized_query]
        )[0]

        # --------------------------------------------------------
        # Step 2: Perform semantic search in ChromaDB
        # --------------------------------------------------------

        collection_count = self.vector_store.collection.count()
        if collection_count == 0:
            return []

        # The original collection was created with Chroma's default L2 metric,
        # but the old code treated that distance as cosine distance. Fetch a
        # wider candidate set, then calculate real cosine similarity ourselves.
        candidate_count = min(max(top_k * 10, 30), collection_count)
        result = self.vector_store.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=candidate_count,
            include=["documents", "metadatas", "embeddings", "distances"],
        )

        """      result RETURNS:-
        {
    "ids": [
        [
            "doc1",
            "doc4"
        ]
    ],

    "documents": [
        [
            "DBMS Assignment due on 10 Aug",
            "DBMS Assignment submission through Moodle"
        ]
    ],

    "metadatas": [
        [
            {
                "page": 12,
                "source": "notice.pdf"
            },

            {
                "page": 15,
                "source": "notice.pdf"
            }
        ]
    ],

    "distances": [
        [
            0.08,
            0.12
        ]
    ]
}
        """

        retrieved_docs = []

        # --------------------------------------------------------
        # Step 3: Check if any documents were found
        # --------------------------------------------------------

        if result["documents"] and len(result["documents"][0]) > 0:

            ids = result["ids"][0]
            metadatas = result["metadatas"][0]
            documents = result["documents"][0]
            distances = result["distances"][0]
            embeddings = result["embeddings"][0]

            cosine_scores = cosine_similarity(
                [query_embedding], embeddings
            )[0]

            # ----------------------------------------------------
            # Step 4: Process each retrieved document
            # ----------------------------------------------------

            candidates = sorted(
                zip(
                    ids,
                    metadatas,
                    documents,
                    distances,
                    cosine_scores,
                ),
                key=lambda item: item[4],
                reverse=True,
            )

            for doc_id, metadata, document, distance, score in candidates:
                similarity_score = float(score)

                # Keep only documents above threshold
                if similarity_score >= score_threshold:

                    retrieved_docs.append({
                        "rank": len(retrieved_docs) + 1,
                        "id": doc_id,
                        "document": document,
                        "metadata": metadata,
                        "distance": distance,
                        "similarity_score": similarity_score
                    })

                if len(retrieved_docs) == top_k:
                    break

            print(f"Retrieved {len(retrieved_docs)} document(s).")

        else:
            print("No matching documents found.")

        return retrieved_docs
