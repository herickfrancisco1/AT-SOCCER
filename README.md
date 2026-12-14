# TP de Futebas

Aplicação para análise de partidas de futebol com dados da StatsBombPy,
FastAPI, Streamlit, LangChain e modelos de linguagem do Groq.

## Objetivo

Consultar eventos de uma partida, gerar resumos e narrações com LLM, analisar e
comparar perfis estatísticos de jogadores e fazer perguntas em linguagem
natural a um agente ReAct equipado com ferramentas.

## Funcionalidades

- Busca de eventos de uma partida pelo ID na StatsBombPy.
- Extração de gols, assistências, cartões e substituições.
- Sumarização da partida com LLM do Groq.
- Perfil estatístico de jogadores: minutos, passes, precisão, passes-chave,
  assistências, finalizações, gols, xG, desarmes, interceptações, recuperações,
  faltas e cartões.
- Narração personalizada nos estilos formal, humorístico e técnico.
- API FastAPI com validação Pydantic para resumo, perfil, narração e agente.
- Interface Streamlit com eventos, resumo, perfil, narração, agente,
  estatísticas e comparação de jogadores.
- Filtros de eventos por time, período e tipo.
- Gráficos de passes, finalizações e tipos de evento.
- Agente ReAct com ferramentas para consultar eventos, perfis, comparação e
  rankings.

## Requisitos

- Python 3.9 ou superior.
- Acesso à internet para consultar os dados abertos da StatsBomb.
- Chave de API do Groq para gerar resumos, narrações e respostas do agente.

## Instalação e configuração

No PowerShell, na pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite `.env` e preencha `GROQ_API_KEY` com sua chave do Groq. `GROQ_MODEL` é
opcional; se omitido, o modelo padrão é `openai/gpt-oss-120b`. Mantenha `.env`
local e não o envie ao GitHub.

A busca de eventos e as funcionalidades estatísticas não dependem da chave do
Groq; resumos, narrações e perguntas ao agente dependem.

## Como executar

### Interface Streamlit

```powershell
python -m streamlit run streamlit_app.py
```

Informe o ID da partida na barra lateral e clique em **Carregar partida**. O
ID de exemplo é `3869685` (Argentina x França, final da Copa do Mundo de 2022).

### API FastAPI

```powershell
python -m uvicorn app.main:app --reload
```

A documentação interativa fica em
[`http://127.0.0.1:8000/docs`](http://127.0.0.1:8000/docs).

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/` | Verifica se a API está funcionando. |
| `POST` | `/match_summary` | Gera o resumo da partida. |
| `POST` | `/player_profile` | Retorna o perfil estatístico de um jogador. |
| `POST` | `/narration` | Gera a narração no estilo escolhido. |
| `POST` | `/ask_agent` | Responde a uma pergunta sobre a partida. |

### Terminal

Consulta a partida de exemplo ou outra partida pelo ID:

```powershell
python -m scripts.check_match
python -m scripts.check_match 3869685
```

O comando exibe os times, a quantidade de eventos e uma amostra de até dez
eventos brutos.

## Testes

Instale as dependências de desenvolvimento e execute os testes:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Os testes usam dados e funções simulados; não consultam a StatsBomb nem a API
do Groq.

## Documentação

- [Arquitetura do projeto](docs/ARCHITECTURE.md)
- [Exemplos de uso e requisições da API](docs/EXAMPLES.md)
