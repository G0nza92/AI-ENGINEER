import os

from dotenv import load_dotenv


def configure_langsmith() -> bool:
    """
    Carga y valida la configuración de LangSmith.

    LangChain y LangGraph detectan automáticamente estas
    variables de entorno y envían las trazas.
    """

    load_dotenv(override=True)

    tracing_enabled = (
        os.getenv("LANGSMITH_TRACING", "false").lower() == "true"
    )

    api_key = os.getenv("LANGSMITH_API_KEY")

    if not tracing_enabled:
        return False

    if not api_key:
        raise ValueError(
            "LANGSMITH_TRACING está habilitado, "
            "pero falta LANGSMITH_API_KEY."
        )

    return True