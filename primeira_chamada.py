from google import genai
from config import obter

cliente = genai.Client(
    api_key=obter("GOOGLE_API_KEY"),
    http_options={"api_version": "v1beta"},
)

resposta = cliente.models.generate_content(
    model=obter("GOOGLE_MODEL"),
    contents="Responda apenas: ambiente ARKY funcionando.",
)

print(resposta.text)
print("---")
print(resposta.usage_metadata)