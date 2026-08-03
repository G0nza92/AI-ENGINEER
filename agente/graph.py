from langgraph.graph import StateGraph, START, END

from agente.state import AgentState

from retrieval.retrieve import retrieve
from ranking.reranker import rerank
from orquestacion.llm import GeminiLLM

# ==========================
# Nodo Retrieval
# ==========================

def retrieval_node(state: AgentState):

    documents = retrieve( query = state["query"], limit = state["top_k"])

    return {
        "documents": documents
    }
# ==========================
# Nodo Re-ranking
# ==========================

def rerank_node(state: AgentState):

    documents = rerank(
        state["query"],
        state["documents"]
    )

    return {
        "documents": documents
    }
def build_context_node(state: AgentState):

    TOP_K = 3

    context = "\n\n".join(
        doc["text"]
        for doc in state["documents"][:TOP_K]
    )

    return {
        "context": context
    }
    # ==========================
# Nodo LLM
# ==========================

def generate_answer_node(state: AgentState):

    llm = GeminiLLM()

    answer = llm.generate(
        question=state["query"],
        context=state["context"]
    )

    return {
        "answer": answer
    }
# ==========================
# Nodo Evaluación
# ==========================
def evaluate_answer_node(state: AgentState):

    MAX_ATTEMPTS = 2

    answer = state["answer"].lower()

    print("\n===== EVALUANDO RESPUESTA =====")

    uses_general_knowledge = (
        "general knowledge" in answer
        or "general medical knowledge" in answer
    )

    if uses_general_knowledge:

        print("→ Se detectó uso de conocimiento general.")

        if state["attempt"] >= MAX_ATTEMPTS:

            print("→ Máximo de intentos alcanzado.")

            return {
                "finished": True
            }

        print("→ Reintentando con más contexto...")

        return {
            "finished": False,
            "attempt": state["attempt"] + 1,
            "top_k": state["top_k"] + 2
        }

    print("→ Respuesta basada únicamente en el contexto.")

    return {
        "finished": True
    }
def should_retry(state: AgentState):

    if state["finished"]:

        return "finish"

    return "retry"
# ==========================
# Construcción del grafo
# ==========================

def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node(
        "retrieval",
        retrieval_node
    )

    graph.add_node(
        "rerank",
        rerank_node
    )

    graph.add_node(
        "build_context",
        build_context_node
    )

    graph.add_node(
        "generate_answer",
        generate_answer_node
    )
    graph.add_node(
        "evaluate_answer",
        evaluate_answer_node
    )
    graph.add_edge(
        START,
        "retrieval"
    )

    graph.add_edge(
        "retrieval",
        "rerank"
    )

    graph.add_edge(
        "rerank",
        "build_context"
    )

    graph.add_edge(
        "build_context",
        "generate_answer"
    )

    graph.add_edge(
        "generate_answer",
        "evaluate_answer"
    )
    graph.add_conditional_edges(
            "evaluate_answer",
            should_retry,
            {
                "finish": END,
                "retry": "retrieval",
            },
    )

    return graph.compile()