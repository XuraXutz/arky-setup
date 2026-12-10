from google import genai
from config import obter

cliente = genai.Client(api_key=obter("GOOGLE_API_KEY"))

for m in cliente.models.list():
    acoes = getattr(m, "supported_actions", None)
    print(m.name, "|", acoes)
