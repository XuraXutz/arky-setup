# ARKY — ambiente base

Ambiente de desenvolvimento do projeto ARKY, com leitura segura de
credenciais, mascaramento de segredos e verificação de ambiente.

## Requisitos

- Python 3.12
- Git
- GitHub CLI
- PowerShell 7

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuração

Copie `.env.example` para `.env` e preencha:

```
GOOGLE_API_KEY=sua-chave-do-google-ai-studio
GOOGLE_MODEL=models/gemini-3.8-flash
```

O arquivo `.env` nunca é versionado.

## Scripts

| Script | O que faz |
| --- | --- |
| `check.ps1` | Confere versões, autenticação e estado do repositório |
| `teste_env.py` | Valida chave e modelo carregados, sem expor a chave |
| `listar_modelos.py` | Lista os modelos disponíveis para a sua chave |
| `primeira_chamada.py` | Chamada de teste à API, com consumo de tokens |

## Decisões

- A chave é lida de `.env` por `config.obter()` e nunca aparece no código.
- `config.mascarar()` mostra só o início e o fim da chave em qualquer log.
- O nome do modelo mora no `.env`: trocar de modelo é configuração, não código.
- A versão da API é fixada em `v1beta`, exigida pelos modelos atuais.