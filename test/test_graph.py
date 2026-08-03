import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from agente.graph import build_graph

graph = build_graph()

result = graph.invoke(
    {
        "query": "What is diabetes?",
        "attempt": 1,
        "top_k": 3 
    }
)

print("\n===== ANSWER =====\n")
print(result["answer"])