import os
from dotenv import load_dotenv

load_dotenv()


def obter(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise RuntimeError(f"{nome} ausente. Preencha no arquivo .env")
    return valor


def mascarar(segredo: str, visivel: int = 4) -> str:
    if len(segredo) <= visivel * 2:
        return "*" * len(segredo)
    meio = "*" * (len(segredo) - visivel * 2)
    return f"{segredo[:visivel]}{meio}{segredo[-visivel:]}"
