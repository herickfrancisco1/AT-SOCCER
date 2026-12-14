# Arquitetura do TP de Futebas

## Visão geral

O projeto possui duas interfaces sobre a mesma base de análise:

1. **FastAPI + LLM do Groq**, para acesso programático aos endpoints.
2. **Streamlit + LangChain**, para exploração visual e perguntas ao agente ReAct.

Os dados das partidas vêm da StatsBombPy. As duas interfaces são
independentes, mas reutilizam os mesmos módulos de análise em `app/`.

## Estrutura

```text
app/
  agent.py       Agente ReAct e ferramentas de análise
  data.py        Busca dos eventos brutos na StatsBombPy
  events.py      Extração e formatação dos eventos principais
  llm.py         Configuração e chamada do LLM do Groq
  main.py        Endpoints da FastAPI
  narration.py   Narração formal, humorística e técnica
  player.py      Perfil estatístico e lista de jogadores
  schemas.py     Modelos Pydantic de entrada e saída
  summary.py     Sumarização da partida com LLM
scripts/
  check_match.py Conferência de uma partida pelo terminal
tests/
  conftest.py    Dados falsos e cliente de teste compartilhados
  test_api.py    Testes dos endpoints
  test_core.py   Testes das funções principais
streamlit_app.py Interface Streamlit
```

## Fluxo de dados

1. O usuário informa o ID da partida.
2. `app/data.py` busca os eventos na StatsBombPy.
3. `app/events.py` extrai gols, assistências, cartões e substituições.
4. `app/player.py` calcula estatísticas dos jogadores.
5. `app/summary.py` e `app/narration.py` enviam os eventos principais ao LLM do Groq.
6. `app/agent.py` disponibiliza ferramentas para o agente consultar eventos, perfis, comparações e rankings.
7. FastAPI e Streamlit apresentam os resultados.

## API FastAPI

A API fica em `app/main.py` e valida entradas e saídas com os modelos
Pydantic de `app/schemas.py`. Os endpoints são:

- `GET /` — verifica se a API está funcionando.
- `POST /match_summary` — gera o resumo da partida com o LLM.
- `POST /player_profile` — retorna o perfil estatístico de um jogador.
- `POST /narration` — gera a narração no estilo formal, humorístico ou técnico.
- `POST /ask_agent` — responde perguntas sobre a partida com o agente ReAct.

Exemplos de requisição e resposta estão em `docs/EXAMPLES.md`. Com a API
rodando, a documentação interativa fica em `http://127.0.0.1:8000/docs`.

## Tratamento de erros

Os endpoints tratam as falhas das integrações com `try/except` e
`HTTPException`: jogador não encontrado retorna `404`, estilo de narração
inválido retorna `400` e falhas ao consultar a StatsBomb ou o LLM do Groq
retornam `502`, sempre com uma mensagem no campo `detail`. Sem a chave
`GROQ_API_KEY` no `.env`, `app/llm.py` levanta um erro claro em vez de
chamar o modelo.

## Testes

A suíte em `tests/` usa dados falsos e funções simuladas, sem chamar a
StatsBomb nem a API do Groq. Para rodar: `python -m pytest -q`.

## Segurança da chave

A chave do Groq fica somente no arquivo `.env` local. O repositório contém
apenas `.env.example`, sem chave real.
