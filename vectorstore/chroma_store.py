from langchain_community.vectorstores import Chroma


class ChromaStore:
    def __init__(self, embedding, persist_dir: str):
        self.embedding = embedding
        self.persist_dir = persist_dir
        self.db = None

    def create(self, documents):
        if not documents:
            raise ValueError("No documents provided for vector store")

        self.db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding,
            persist_directory=self.persist_dir,
        )
        self.db.persist()

    def get_retriever(self, k=5):
        if self.db is None:
            raise ValueError("Vector store not initialized. Call create() first.")

        return self.db.as_retriever(search_kwargs={"k": k})
