# Exemplos de uso

Os exemplos usam a partida `3869685` (Argentina x França, final da Copa do
Mundo de 2022). Os textos e números das respostas abaixo são ilustrativos: os
resultados reais dependem dos dados StatsBomb e, nas operações com LLM, da
resposta do Groq.

## Preparar a API

Configure `GROQ_API_KEY` no arquivo `.env` e inicie a API na raiz do projeto:

```powershell
python -m uvicorn app.main:app --reload
```

Os exemplos assumem que a API está disponível em
`http://127.0.0.1:8000`. A documentação interativa também pode ser acessada em
`http://127.0.0.1:8000/docs`.

Para fazer uma requisição no PowerShell, use `Invoke-RestMethod`, por exemplo:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/match_summary" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"match_id":3869685}'
```

## Resumo da partida

`POST /match_summary`

Requisição:

```json
{
  "match_id": 3869685
}
```

Resposta:

```json
{
  "match_id": 3869685,
  "summary": "A Argentina venceu a França nos pênaltis após empate por 3 a 3..."
}
```

## Perfil de jogador

`POST /player_profile`

Requisição:

```json
{
  "match_id": 3869685,
  "player_name": "Lionel Andrés Messi Cuccittini"
}
```

Resposta:

```json
{
  "player": "Lionel Andrés Messi Cuccittini",
  "team": "Argentina",
  "position": "Right Center Forward",
  "minutes_played": 124,
  "passes": 60,
  "completed_passes": 50,
  "pass_accuracy_percent": 83.3,
  "key_passes": 3,
  "assists": 1,
  "shots": 6,
  "goals": 3,
  "expected_goals": 1.8,
  "tackles": 0,
  "interceptions": 0,
  "ball_recoveries": 2,
  "fouls_committed": 1,
  "cards": 0
}
```

Use o nome do jogador como aparece nos eventos da partida. Se ele não for
encontrado, a API retorna `404`.

## Narração personalizada

`POST /narration`

O campo `style` aceita `formal`, `humorístico` ou `técnico`.

Requisição:

```json
{
  "match_id": 3869685,
  "style": "humorístico"
}
```

Resposta:

```json
{
  "match_id": 3869685,
  "style": "humorístico",
  "narration": "A bola rolou e a Argentina começou pressionando..."
}
```

## Pergunta ao agente ReAct

`POST /ask_agent`

O agente consulta suas ferramentas de eventos, perfil, comparação e ranking
para responder sobre a partida.

Requisição:

```json
{
  "match_id": 3869685,
  "question": "Quem deu mais passes na partida?"
}
```

Resposta:

```json
{
  "match_id": 3869685,
  "question": "Quem deu mais passes na partida?",
  "answer": "O ranking de passes indica os jogadores com mais passes na partida..."
}
```

## Interface Streamlit

Inicie a interface na raiz do projeto:

```powershell
streamlit run streamlit_app.py
```

Carregue uma partida usando o campo na barra lateral. As abas permitem
consultar eventos principais, gerar resumo e narração, visualizar o perfil de
um jogador, perguntar ao agente, filtrar eventos por time/período/tipo, ver
gráficos e comparar dois jogadores.

## Consulta pelo terminal

Sem argumento, o script usa a partida de exemplo. Também é possível informar
outro ID:

```powershell
python -m scripts.check_match
python -m scripts.check_match 3869685
```

O comando imprime os times, a quantidade de eventos e uma amostra de até dez
eventos. Essa consulta não precisa de uma chave do Groq.
