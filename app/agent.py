"""Agente ReAct com ferramentas para analisar uma partida (etapa 8)."""

import json

from langchain.agents import create_agent
from langchain.tools import tool

from app.data import get_raw_match_events
from app.events import events_as_text, extract_main_events
from app.llm import get_llm
from app.player import get_player_profile


def build_tools(match_id: int) -> list:
    """Cria as ferramentas do agente para uma partida específica."""

    @tool
    def main_events() -> str:
        """Consulta gols, assistências, cartões e substituições da partida."""
        events = get_raw_match_events(match_id)
        return events_as_text(extract_main_events(events))

    @tool
    def player_profile(player_name: str) -> str:
        """Consulta o perfil estatístico de um jogador pelo nome completo."""
        profile = get_player_profile(match_id, player_name)
        return json.dumps(profile, ensure_ascii=False)

    @tool
    def compare_players(player_a: str, player_b: str) -> str:
        """Compara as estatísticas de dois jogadores da partida."""
        comparison = {
            player_a: get_player_profile(match_id, player_a),
            player_b: get_player_profile(match_id, player_b),
        }
        return json.dumps(comparison, ensure_ascii=False)

    @tool
    def ranking(metric: str, period: int = 0) -> str:
        """Ranking de jogadores por passes, finalizações, gols ou desarmes.

        Use metric com um destes valores: passes, shots, goals ou tackles.
        Use period 0 para a partida inteira, 1 para o primeiro tempo
        e 2 para o segundo tempo.
        """
        events = get_raw_match_events(match_id)
        if period:
            events = events[events["period"] == period]

        if metric == "passes":
            selected = events[events["type"] == "Pass"]
        elif metric == "shots":
            selected = events[events["type"] == "Shot"]
        elif metric == "goals":
            selected = events[
                (events["type"] == "Shot")
                & (events["shot_outcome"] == "Goal")
            ]
        elif metric == "tackles":
            selected = events[
                (events["type"] == "Duel")
                & (events["duel_type"] == "Tackle")
            ]
        else:
            return "Métrica inválida. Use passes, shots, goals ou tackles."

        counts = selected["player"].value_counts().head(10)
        return counts.to_string()

    return [main_events, player_profile, compare_players, ranking]


def ask_agent(match_id: int, question: str) -> str:
    """Pergunta ao agente ReAct sobre uma partida."""
    agent = create_agent(
        model=get_llm(),
        tools=build_tools(match_id),
        system_prompt=(
            "Você é um analista de futebol. Responda em português "
            "brasileiro usando obrigatoriamente as ferramentas para "
            "consultar os dados da partida. Não invente estatísticas. "
            "Se precisar do nome completo de um jogador, consulte os "
            "eventos principais ou o ranking antes de responder."
        ),
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"recursion_limit": 12},
    )
    return str(result["messages"][-1].content)