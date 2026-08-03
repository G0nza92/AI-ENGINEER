import os
import time

from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

MODEL = "gemini-flash-latest"


class GeminiLLM:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("No se encontró GEMINI_API_KEY")

        # Inicializar el modelo Gemini mediante LangChain
        self.llm = ChatGoogleGenerativeAI(
            model=MODEL,
            google_api_key=api_key,
            temperature=0
        )

        # Prompt del sistema
        template = """
You are a medical AI assistant.

Your task is to answer questions using the retrieved medical documents.

Rules:

1. Use the retrieved context as the primary source.
2. Summarize the relevant information found in the context.
3. If the context does not fully answer the question, complete the answer with general medical knowledge.
4. Clearly indicate which parts come from the retrieved documents and which parts come from general knowledge.
5. Never invent studies, statistics, or clinical evidence.
6. Never diagnose or prescribe treatments.
7. Keep the answer clear, concise and professional.

Retrieved Context:
{context}

Question:
{question}

Answer:
"""

        # Crear el PromptTemplate una sola vez
        prompt = PromptTemplate.from_template(template)

        # Crear la cadena una sola vez
        self.chain = (
            prompt
            | self.llm
            | StrOutputParser()
        )

    def generate(self, question: str, context: str) -> str:
        """
        Genera una respuesta utilizando la cadena de LangChain.
        """

        for attempt in range(3):

            try:

                response = self.chain.invoke(
                    {
                        "context": context,
                        "question": question
                    }
                )

                return response

            except Exception as e:

                print(f"Intento {attempt + 1} falló: {e}")

                time.sleep(2)

        return "The language model is temporarily unavailable."