class Config:
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
    RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    CHROMA_DIR = "chroma_db"
    TOP_K = 5
    FINAL_K = 3
