# Arquitetura

O projeto reúne uma camada de acesso aos eventos StatsBomb, operações de análise
de partidas, uma interface Streamlit e uma integração com o Groq. Também há um
módulo FastAPI, cuja integração com os modelos de requisição e resposta está em
desenvolvimento.

## Fluxo de dados

```text
Streamlit (streamlit_app.py)          Terminal (scripts/check_match.py)
             │                                      │
             └──────────────────┬───────────────────┘
                                ▼
                  app.data.get_raw_match_events
                                │
                   StatsBombPy (sb.events)
                                │
                    pandas.DataFrame
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
        app.events         app.player        app.agent
              │                 │                 │
              ▼                 │            ferramentas
       app.summary             │            de consulta
       app.narration             └────────┬────────┘
              │                           │
              └─────────────┬─────────────┘
                            ▼
                         app.llm
                            │
                      API do Groq
```

## Componentes

- `app/data.py` consulta os eventos com StatsBombPy, monta dados básicos da
  partida e mantém em cache até 16 resultados por processo.
- `app/events.py` extrai gols, assistências, cartões e substituições e os
  formata para exibição ou envio ao modelo.
- `app/player.py` calcula estatísticas individuais, como passes, finalizações,
  gols, desarmes e minutos estimados em campo.
- `app/summary.py` e `app/narration.py` preparam os eventos principais e pedem
  ao modelo do Groq um resumo ou uma narração em estilo selecionado.
- `app/agent.py` configura o agente e suas ferramentas para consultar eventos,
  perfis de jogadores, comparações e rankings.
- `app/llm.py` carrega as configurações do ambiente e cria o cliente Groq.
- `streamlit_app.py` oferece a interface para carregar uma partida e acessar
  as análises.
- `scripts/check_match.py` fornece uma inspeção rápida no terminal.
- `app/main.py` contém as rotas planejadas para a API FastAPI. No estado atual,
  `app/schemas.py` não define todos os modelos importados pela API; por isso, a
  API não está pronta para execução.

## Configuração e limites

- A consulta de eventos usa os dados abertos da StatsBomb e requer internet,
  mas não requer credenciais da StatsBomb.
- As funções de resumo, narração e agente dependem de uma chave `GROQ_API_KEY`
  definida no arquivo `.env`. `GROQ_MODEL` pode selecionar o modelo; sem essa
  variável, usa-se `openai/gpt-oss-120b`.
- A consulta de eventos valida IDs positivos e gera erro quando a partida não
  contém eventos.
- O cache de até 16 partidas é em memória e vale apenas durante a execução de
  cada processo.
- Os dados fornecidos à análise vêm dos eventos registrados pela StatsBomb. O
  agente deve consultar suas ferramentas para responder perguntas sobre a
  partida.
