# TP de Futebas

Aplicação em Python para explorar partidas dos dados abertos da StatsBomb.
Permite consultar eventos de uma partida, gerar resumos e narrações, analisar
estatísticas de jogadores e fazer perguntas sobre os dados com um agente de IA.

## Funcionalidades

- Consulta e cache local dos eventos de uma partida StatsBomb.
- Prévia dos eventos brutos pelo terminal.
- Interface web em Streamlit com eventos, resumo, perfil de jogador, narração e
  perguntas ao agente.
- Resumos, narrações e respostas do agente gerados usando o Groq.
- API FastAPI em desenvolvimento. A integração dos modelos de entrada e saída
  está pendente; use a interface Streamlit enquanto a API não estiver pronta.

## Requisitos

- Python 3.9 ou superior
- Acesso à internet para consultar os dados abertos da StatsBomb
- Chave de API do Groq para gerar resumos, narrações e respostas do agente

## Configuração

No PowerShell, na pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite `.env` e defina `GROQ_API_KEY` com sua chave do Groq. `GROQ_MODEL` é
opcional; se omitido, o projeto usa `openai/gpt-oss-120b`.

## Executar

### Interface web

```powershell
streamlit run streamlit_app.py
```

Na barra lateral, informe o ID de uma partida e clique em **Carregar partida**.
O ID de exemplo é `3869685` (Argentina x França, final da Copa do Mundo de
2022). As abas permitem explorar os eventos principais, gerar um resumo,
consultar o perfil de um jogador, gerar uma narração formal, humorística ou
técnica e perguntar ao agente sobre a partida.

### Terminal

Para consultar a partida de exemplo:

```powershell
python -m scripts.check_match
```

Para consultar outra partida disponível:

```powershell
python -m scripts.check_match 3869685
```

O comando exibe os times, o total de eventos e até dez eventos brutos. Essa
consulta usa os dados abertos da StatsBomb e não requer chave do Groq.

## Estrutura do projeto

```text
app/
  agent.py          Agente e ferramentas para consultar dados da partida
  data.py           Acesso aos eventos StatsBomb e cache
  events.py         Extração e formatação dos eventos principais
  llm.py            Cliente Groq e chamadas ao modelo
  main.py           Rotas da API FastAPI (em desenvolvimento)
  narration.py      Narração personalizada
  player.py         Estatísticas e perfil de jogador
  schemas.py        Modelos da API (integração pendente)
  summary.py        Geração do resumo da partida
scripts/
  check_match.py    Consulta rápida pelo terminal
docs/
  ARCHITECTURE.md   Componentes e fluxo de dados
streamlit_app.py    Interface web
requirements.txt    Dependências de execução
requirements-dev.txt Dependências de desenvolvimento
```

Os eventos consultados são mantidos em cache em memória para até 16 partidas
por processo. Consulte [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) para mais
detalhes sobre os componentes e seus fluxos.
