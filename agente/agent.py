import time

from agente.graph import build_graph
from observabilidad.logger import logger


class MedicalAIAgent:
    """
    Wrapper del agente LangGraph.

    Recibe una consulta, inicializa el estado del grafo
    y devuelve la respuesta final.
    """

    def __init__(self):
        self.graph = build_graph()

    def run(self, query: str) -> str:
        
        query = query.strip()

        if not query:
            raise ValueError("La consulta no puede estar vacía.")

        logger.info(f"Consulta recibida: {query}")

        start = time.time()

        result = self.graph.invoke(
            {
                "query": query,
                "attempt": 1,
                "top_k": 3,
            }
        )

        total_time = time.time() - start

        logger.info(
            f"Agente LangGraph finalizado en {total_time:.2f} segundos."
        )

        logger.info(
            f"Intentos realizados: {result.get('attempt', 1)}."
        )

        logger.info(
            f"Top-K final utilizado: {result.get('top_k', 3)}."
        )

        return result["answer"]