from typing import List, TypedDict

from langgraph.graph import END, StateGraph


# Define state (data passed between steps)
class RAGState(TypedDict):
    query: str
    docs: List
    context: str
    answer: str


# Node 1: Retrieve
def retrieve_node(state, retriever):
    docs = retriever.invoke(state["query"])
    return {"docs": docs}


# Node 2: Rerank
def rerank_node(state, reranker):
    docs = reranker.rerank(state["query"], state["docs"])
    return {"docs": docs}


# Node 3: Build Context
def context_node(state):
    context = "\n\n".join([doc.page_content for doc in state["docs"]])
    return {"context": context}


# Node 4: LLM
def llm_node(state, llm):
    answer = llm.generate(state["query"], state["context"])
    return {"answer": answer}


# Build graph
def build_graph(retriever, reranker, llm):
    graph = StateGraph(RAGState)

    graph.add_node("retrieve", lambda state: retrieve_node(state, retriever))
    graph.add_node("rerank", lambda state: rerank_node(state, reranker))
    graph.add_node("context", context_node)
    graph.add_node("llm", lambda state: llm_node(state, llm))

    graph.set_entry_point("retrieve")

    graph.add_edge("retrieve", "rerank")
    graph.add_edge("rerank", "context")
    graph.add_edge("context", "llm")
    graph.add_edge("llm", END)

    return graph.compile()
