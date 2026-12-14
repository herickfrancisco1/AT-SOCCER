"""Perfil estatístico de um jogador em uma partida (etapa 4)."""

import pandas as pd

from app.data import get_raw_match_events


def list_players(events: pd.DataFrame) -> list[str]:
    """Lista os jogadores que aparecem nos eventos da partida."""
    players = events["player"].dropna().unique()
    return sorted(players)


def _count_true(events: pd.DataFrame, column: str) -> int:
    """Conta quantas linhas têm True em uma coluna, se ela existir."""
    if column not in events.columns:
        return 0
    return int((events[column] == True).sum())  # noqa: E712


def _minutes_played(events: pd.DataFrame, player_name: str) -> int:
    """Estima os minutos jogados a partir das substituições."""
    substitutions = events[events["type"] == "Substitution"]

    start = 0
    entered = substitutions[
        substitutions["substitution_replacement"] == player_name
    ]
    if not entered.empty:
        start = int(entered.iloc[0]["minute"])

    left = substitutions[substitutions["player"] == player_name]
    if not left.empty:
        end = int(left.iloc[0]["minute"])
    else:
        # Sem substituição: jogou até o fim do tempo de jogo,
        # ignorando o período 5, que é a disputa de pênaltis.
        end = int(events[events["period"] < 5]["minute"].max())

    return max(end - start, 0)


def get_player_profile(match_id: int, player_name: str) -> dict:
    """Monta o perfil de um jogador na partida informada."""
    events = get_raw_match_events(match_id)
    player_events = events[events["player"] == player_name]

    if player_events.empty:
        raise ValueError(f"Jogador não encontrado na partida: {player_name}")

    passes = player_events[player_events["type"] == "Pass"]
    completed_passes = passes[passes["pass_outcome"].isna()]
    shots = player_events[player_events["type"] == "Shot"]
    goals = shots[shots["shot_outcome"] == "Goal"]
    tackles = player_events[
        (player_events["type"] == "Duel")
        & (player_events["duel_type"] == "Tackle")
    ]

    cards = 0
    for column in ("foul_committed_card", "bad_behaviour_card"):
        if column in player_events.columns:
            cards += int(player_events[column].notna().sum())

    return {
        "player": player_name,
        "team": player_events.iloc[0]["team"],
        "position": player_events["position"].mode().iloc[0],
        "minutes_played": _minutes_played(events, player_name),
        "passes": len(passes),
        "completed_passes": len(completed_passes),
        "pass_accuracy_percent": round(
            len(completed_passes) / len(passes) * 100, 1
        ) if len(passes) else 0.0,
        "key_passes": _count_true(passes, "pass_shot_assist"),
        "assists": _count_true(passes, "pass_goal_assist"),
        "shots": len(shots),
        "goals": len(goals),
        "expected_goals": round(float(shots["shot_statsbomb_xg"].sum()), 2),
        "tackles": len(tackles),
        "interceptions": int((player_events["type"] == "Interception").sum()),
        "ball_recoveries": int((player_events["type"] == "Ball Recovery").sum()),
        "fouls_committed": int((player_events["type"] == "Foul Committed").sum()),
        "cards": cards,
    }