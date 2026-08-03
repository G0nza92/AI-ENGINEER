from orquestacion.llm import GeminiLLM

llm = GeminiLLM()

context = """
Diabetes is a chronic health condition that occurs when the body cannot properly produce or use insulin.
"""

question = "What is diabetes?"

answer = llm.generate(question, context)

print(answer)