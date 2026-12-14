"""Sumarização textual de uma partida com o Groq (etapa 3)."""

from app.data import get_raw_match_events
from app.events import events_as_text, extract_main_events
from app.llm import ask_llm

SYSTEM_PROMPT = (
    "Você é um analista de futebol. Escreva em português brasileiro, "
    "de forma clara e objetiva, usando apenas os eventos fornecidos. "
    "Não invente lances, jogadores ou resultados."
)


def summarize_match(match_id: int) -> str:
    """Busca os eventos da partida e gera um resumo com o LLM."""
    events = get_raw_match_events(match_id)
    main_events = extract_main_events(events)
    events_text = events_as_text(main_events)

    user_prompt = (
        "Resuma a partida abaixo em dois ou três parágrafos, destacando "
        "os gols, as assistências, os cartões e as substituições mais "
        "importantes, na ordem em que aconteceram.\n\n"
        f"Eventos principais:\n{events_text}"
    )

    return ask_llm(SYSTEM_PROMPT, user_prompt)