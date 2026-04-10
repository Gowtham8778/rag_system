from config import Config
from llm.gemini_llm import GeminiLLM
from loaders.loader_factory import LoaderFactory
from pipeline.langgraph_flow import build_graph
from pipeline.rag_pipeline import RAGPipeline
from processing.chunker import DocumentChunker
from processing.embeddings import EmbeddingModel
from reranker.cross_encoder_reranker import CrossEncoderReranker
from vectorstore.chroma_store import ChromaStore


def main():
    file_path = r"C:\Users\gowtham.kodivel\Downloads\AMZN-Q4-2025-Earnings-Release.pdf"
    query = "What is Amazon's Q4 revenue?"

    # Loader
    loader = LoaderFactory.get_loader(file_path)

    # Components
    chunker = DocumentChunker()
    embedder = EmbeddingModel(Config.EMBEDDING_MODEL)
    store = ChromaStore(embedder, Config.CHROMA_DIR)
    reranker = CrossEncoderReranker(Config.RERANK_MODEL)
    llm = GeminiLLM()

    # Pipeline (used for ingestion only)
    pipeline = RAGPipeline(
        loader=loader,
        chunker=chunker,
        embedder=embedder,
        store=store,
        reranker=reranker,
        llm=llm,
    )

    # Ingest data
    pipeline.ingest(file_path)

    # Build LangGraph
    graph = build_graph(
        pipeline.retriever,
        reranker,
        llm,
    )

    # Execute graph
    result = graph.invoke({"query": query})

    print("\nFinal Answer:\n")
    print(result["answer"])


if __name__ == "__main__":
    main()
