# Arquitetura atual

O projeto está na etapa inicial de ingestão e inspeção de eventos de partidas.
Atualmente, a execução é feita por um script de terminal; ainda não há API,
interface web, agente ou geração de resumos com LLM.

## Fluxo de dados

```text
Usuário
  │
  └── python -m scripts.check_match [match_id]
        
        ─ interpreta o ID (ou usa EXAMPLE_MATCH_ID)
        ── app.data.get_match_data(match_id)
              │
              ── app.data.get_raw_match_events(match_id)
                    
                    ── valida o ID
                    ── consulta StatsBombPy (sb.events)
                    ── retorna eventos em um pandas.DataFrame
                          
                          ── script imprime times, total e amostra
```

## Componentes

- `app/data.py` concentra o acesso à fonte StatsBomb. Busca os eventos
  brutos, monta o pacote com ID, times, total de eventos e DataFrame, e oferece
  funções auxiliares para listar times e jogadores.
  
- `scripts/check_match.py` é o ponto de entrada de linha de comando. Usa a
  partida de exemplo quando nenhum ID é informado; com um ID, consulta essa
  partida e imprime até dez eventos disponíveis.
- `app/__init__.py` identifica `app` como pacote e declara sua versão.

## Comportamento e limites

- A fonte é a StatsBombPy, usando dados abertos. É necessário acesso à internet
  para buscar partidas; credenciais não são necessárias para dados abertos.

- `get_raw_match_events` mantém em cache, na memória do processo, até 16
  resultados de consulta.

- IDs não positivos e partidas sem eventos causam `MatchNotFoundError`.

- O DataFrame mantém o formato fornecido pela biblioteca. O script seleciona
  as colunas disponíveis entre minuto, tipo de evento, time e jogador para a
  prévia.
  
- Os módulos de eventos derivados, perfis, sumarização, narração, API,
  Streamlit e agente que apareciam na visão anterior ainda não estão presentes
  no código atual.
