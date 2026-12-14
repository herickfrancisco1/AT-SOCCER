"""Eventos principais de uma partida (etapa 3).

Separa gols, assistências, cartões e substituições do DataFrame
bruto da StatsBomb, para alimentar a sumarização com o Groq.
"""

import pandas as pd


def extract_main_events(events: pd.DataFrame) -> list[dict]:
    """Retorna os lances principais da partida, em ordem de minuto."""
    main_events = []

    ordered = events.sort_values(["period", "minute", "second"])

    for _, row in ordered.iterrows():
        # Período 5 é a disputa de pênaltis, não entra no resumo do jogo.
        if row["period"] > 4:
            continue

        minute = int(row["minute"])
        team = row["team"]
        player = row["player"]
        event_type = row["type"]

        if event_type == "Shot" and row.get("shot_outcome") == "Goal":
            main_events.append(
                {"minute": minute, "team": team, "player": player, "detail": "Gol"}
            )
        elif event_type == "Pass" and row.get("pass_goal_assist") == True:
            main_events.append(
                {
                    "minute": minute,
                    "team": team,
                    "player": player,
                    "detail": "Assistência para gol",
                }
            )
        elif event_type == "Substitution":
            replacement = row.get("substitution_replacement")
            detail = f"Sai {player}, entra {replacement}"
            main_events.append(
                {"minute": minute, "team": team, "player": player, "detail": detail}
            )

        for column in ("foul_committed_card", "bad_behaviour_card"):
            card = row.get(column)
            if pd.notna(card):
                main_events.append(
                    {"minute": minute, "team": team, "player": player, "detail": card}
                )

    return main_events


def events_as_text(main_events: list[dict]) -> str:
    """Transforma a lista de eventos em texto, para enviar ao LLM."""
    if not main_events:
        return "Nenhum evento principal registrado."

    lines = []
    for event in main_events:
        lines.append(
            f"- {event['minute']}' [{event['team']}] "
            f"{event['detail']}: {event['player']}"
        )
    return "\n".join(lines)