import os
from openinference.instrumentation.langchain import LangChainInstrumentor
from dotenv import load_dotenv
from phoenix.otel import register


def configure_arize() -> bool:
    """
    Configura Arize Phoenix para capturar trazas
    de LangChain y LangGraph.
    """

    load_dotenv(override=True)

    enabled = (
        os.getenv("PHOENIX_TRACING", "false").lower() == "true"
    )

    if not enabled:
        return False

    api_key = os.getenv("PHOENIX_API_KEY")
    endpoint = os.getenv("PHOENIX_COLLECTOR_ENDPOINT")
    project_name = os.getenv(
        "PHOENIX_PROJECT_NAME",
        "medical-ai-assistant",
    )

    if not api_key:
        raise ValueError(
            "PHOENIX_TRACING está habilitado, "
            "pero falta PHOENIX_API_KEY."
        )

    if not endpoint:
        raise ValueError(
            "PHOENIX_TRACING está habilitado, "
            "pero falta PHOENIX_COLLECTOR_ENDPOINT."
        )

    register(
        project_name=project_name,
        endpoint=endpoint,
        protocol="http/protobuf",
        auto_instrument=True,
        batch=False,
        verbose=False,
    )
    LangChainInstrumentor().instrument()
    return True