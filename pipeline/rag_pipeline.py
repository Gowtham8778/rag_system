class RAGPipeline:
    def __init__(self, loader, chunker, embedder, store, reranker, llm):
        self.loader = loader
        self.chunker = chunker
        self.embedder = embedder
        self.store = store
        self.reranker = reranker
        self.llm = llm
        self.retriever = None

    def ingest(self, file_path: str):
        text = self.loader.load(file_path)

        if not text.strip():
            raise ValueError("Loaded document is empty")

        docs = self.chunker.split(text)

        if not docs:
            raise ValueError("No chunks created")

        self.store.create(docs)
        self.retriever = self.store.get_retriever()

    def query(self, query: str):
        if self.retriever is None:
            raise ValueError("Run ingest() before querying")

        # Step 1: Retrieve
        docs = self.retriever.invoke(query)

        # Step 2: Rerank
        docs = self.reranker.rerank(query, docs)

        # Step 3: Build context
        context = "\n\n".join([doc.page_content for doc in docs])

        # Step 4: LLM
        answer = self.llm.generate(query, context)

        return answer
