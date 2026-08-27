import os

from sentence_transformers import SentenceTransformer


class EmbeddingManager:
    # Execute when the object is created
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model_name = os.getenv("EMBEDDING_MODEL", model_name)
        self.cache_dir = os.getenv("MODEL_CACHE_DIR")
        print("Loading Model...", self.model_name)

        model_options = {}
        if self.cache_dir:
            os.makedirs(self.cache_dir, exist_ok=True)
            model_options["cache_folder"] = self.cache_dir

        try:
            # Start immediately when the model is already cached. This avoids
            # slow network retries in offline or restricted environments.
            self.model = SentenceTransformer(
                self.model_name,
                local_files_only=True,
                **model_options,
            )
        except OSError:
            # First run: allow SentenceTransformers to download the model.
            self.model = SentenceTransformer(
                self.model_name,
                **model_options,
            )
        print("Embedding dimensions= ", self.model.get_embedding_dimension())
    
    def generate_embedding(self, text):
        embedding = self.model.encode(
            text,
            show_progress_bar=False,
            normalize_embeddings=True,
        )
        return embedding
        
