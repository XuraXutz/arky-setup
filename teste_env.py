from config import obter, mascarar

chave = obter("GOOGLE_API_KEY")
modelo = obter("GOOGLE_MODEL")

print("Chave carregada:", mascarar(chave))
print("Tamanho:", len(chave), "caracteres")
print("Modelo:", modelo)
