import chromadb
import uuid
import os
import shutil


class VectorStoreManager:
    def __init__(
        self,
        DB_directory=None,
        collection_name="pdf_documents",
    ):  # collection as a table. in sql

        self.collection_name = collection_name
        self.DB_directory = DB_directory or os.getenv(
            "VECTOR_DB_PATH",
            "data/vectore_store",
        )
        self.collection = None  # initially None, because we havent connected yet
        self.client = None  # to connect vector DB, initially None
        self._initialize_store()

    # Private function for the initialize store,
    def _initialize_store(self):
        self._seed_store_if_empty()
        os.makedirs(self.DB_directory, exist_ok=True)

        # This is the connection to ChromaDB. And Persistent means Save everything permanently.
        self.client = chromadb.PersistentClient(path=self.DB_directory)

        # Create the collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"description: ": "Vector collection store for the embedding"},
        )

        print("initialized the vector store with collections: ", self.collection_name)
        print("docs in collection: ", self.collection.count())

    def _seed_store_if_empty(self):
        """Copy the bundled Chroma store to a new persistent disk once."""
        database_file = os.path.join(self.DB_directory, "chroma.sqlite3")
        if os.path.exists(database_file):
            return

        seed_directory = os.getenv(
            "VECTOR_DB_SEED_PATH",
            "data/vectore_store",
        )
        seed_database = os.path.join(seed_directory, "chroma.sqlite3")

        if (
            os.path.abspath(seed_directory) != os.path.abspath(self.DB_directory)
            and os.path.exists(seed_database)
        ):
            print("Seeding persistent vector store from", seed_directory)
            os.makedirs(self.DB_directory, exist_ok=True)
            shutil.copytree(
                seed_directory,
                self.DB_directory,
                dirs_exist_ok=True,
            )

    # Function to add all documrnts in the vectorDB
    # IN chromaDB {chuks === documents}
    def add_documents(self, documents, embeddings):
        if len(documents) != len(embeddings):
            raise ValueError("Number of chukks does not match")

        # ids, embeddings, chunks(documents), metadata
        # We have to extract this info from the chunks and the embeddings, so use zip()
        ids = []
        all_metadata = []
        document_content = []
        embeddings_list = []

        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            doc_id = f"doc_{uuid.uuid4()}"  # generate unique id
            ids.append(doc_id)

            metadata = dict(doc.metadata)
            all_metadata.append(metadata)

            document_content.append(doc.page_content)

            embeddings_list.append(embedding.tolist())

        self.collection.add(  # collection.add() is an inbuilt method provided by ChromaDB.
            ids=ids,
            metadatas=all_metadata,
            documents=document_content,
            embeddings=embeddings_list,
        )

        print("Total Document added in the vectore store: ", len(document_content))
