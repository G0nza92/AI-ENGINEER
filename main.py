from pipeline import run_pipeline
from observabilidad.langsmith_config import configure_langsmith
from observabilidad.arize_config import configure_arize


def main():

    langsmith_enabled = configure_langsmith()

    if langsmith_enabled:
        print("[Observabilidad] LangSmith habilitado.")

    arize_enabled = configure_arize()

    if arize_enabled:
        print("[Observabilidad] Arize Phoenix habilitado.")

    query = input("Ingrese una consulta: ")

    answer = run_pipeline(query)

    print("\n===== RESPUESTA =====\n")

    print(answer)


if __name__ == "__main__":
    main()