"""Narração personalizada de uma partida com o Groq (etapa 6)."""

from app.data import get_raw_match_events
from app.events import events_as_text, extract_main_events
from app.llm import ask_llm

# Estilos de narração exigidos pelo trabalho.
STYLE_INSTRUCTIONS = {
    "formal": (
        "Narre como um locutor esportivo clássico de televisão, "
        "com linguagem elegante, clara e emocionante, sem gírias."
    ),
    "humorístico": (
        "Narre com humor leve e comentários engraçados, como um "
        "amigo assistindo ao jogo no bar, sem ofender ninguém."
    ),
    "técnico": (
        "Narre como um comentarista tático, explicando posicionamento, "
        "transições, pressão, espaços e decisões das equipes."
    ),
}


def narrate_match(match_id: int, style: str) -> str:
    """Gera a narração da partida no estilo escolhido."""
    if style not in STYLE_INSTRUCTIONS:
        raise ValueError(
            "Estilo inválido. Use: formal, humorístico ou técnico."
        )

    events = get_raw_match_events(match_id)
    main_events = extract_main_events(events)
    events_text = events_as_text(main_events)

    system_prompt = (
        "Você é um narrador de futebol brasileiro. Use apenas os "
        "eventos fornecidos e não invente lances, jogadores ou placar. "
        + STYLE_INSTRUCTIONS[style]
    )
    user_prompt = (
        "Narre esta partida em três ou quatro parágrafos, seguindo "
        "a ordem dos acontecimentos e destacando gols, assistências, "
        "cartões e substituições importantes.\n\n"
        f"Eventos principais:\n{events_text}"
    )

    return ask_llm(system_prompt, user_prompt)