from agente.agent import MedicalAIAgent


def run_pipeline(query: str) -> str:

    agent = MedicalAIAgent()

    return agent.run(query)


if __name__ == "__main__":

    query = "What is diabetes?"

    answer = run_pipeline(query)

    print("\n===== RESPUESTA =====\n")

    print(answer)