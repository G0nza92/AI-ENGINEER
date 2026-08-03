import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-flash-latest"

print(f"Usando modelo: {MODEL}")

response = client.models.generate_content(
    model=MODEL,
    contents="Explain what diabetes is in two sentences."
)

print("\nRespuesta:\n")
print(response.text)