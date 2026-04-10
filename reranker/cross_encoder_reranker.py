from sentence_transformers import CrossEncoder


class CrossEncoderReranker:
    def __init__(self, model_name: str):
        self.model = CrossEncoder(model_name)

    def rerank(self, query, docs, top_k=3):
        if not docs:
            return []

        pairs = [(query, doc.page_content) for doc in docs]
        scores = self.model.predict(pairs)

        scored_docs = list(zip(docs, scores))
        ranked_docs = sorted(scored_docs, key=lambda x: x[1], reverse=True)

        return [doc for doc, _ in ranked_docs[:top_k]]
