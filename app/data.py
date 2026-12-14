"""Busca e organiza os eventos brutos de uma partida na StatsBomb.

Esta é a porta de entrada dos dados (Etapa 1). O resto do projeto —
resumos, perfis, API, Streamlit e agente — fala só com o que está aqui.
Se um dia a fonte de dados mudar, o impacto fica concentrado neste arquivo.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Any

import pandas as pd

# Final da Copa de 2022 (Argentina x França) nos dados abertos da StatsBomb.
# Bom ID de referência para testar rápido sem ficar caçando partida.
EXAMPLE_MATCH_ID = 3869685


class MatchNotFoundError(ValueError):
    """Disparado quando a StatsBomb não devolve eventos para a partida pedida."""


@lru_cache(maxsize=16)
def get_raw_match_events(match_id: int) -> pd.DataFrame:
    """Busca os eventos brutos de uma partida direto da StatsBombPy.

    Usa cache em memória para as últimas 16 partidas consultadas, evitando
    repetir chamadas à toa durante testes ou exploração.

    Args:
        match_id: Identificador da partida nos dados abertos (ex.: 3869685).

    Returns:
        Um DataFrame com um evento por linha (passes, chutes, disputas etc.),
        do jeito que a biblioteca entrega.

    Raises:
        MatchNotFoundError: Se o ID for inválido ou não trouxer nenhum evento.
    """
    if match_id <= 0:
        raise MatchNotFoundError(
            f"O ID de partida {match_id} não faz sentido; use um número positivo."
        )

    # Importamos só aqui dentro para não travar importações leves ou ambientes
    # onde o statsbombpy ainda não foi instalado.
    from statsbombpy import sb

    events = sb.events(match_id=match_id)
    if events is None or len(events) == 0:
        raise MatchNotFoundError(
            f"Não achei eventos para a partida {match_id}. "
            "Vale conferir se esse ID existe mesmo nos dados abertos da StatsBomb."
        )

    return events


def get_match_data(match_id: int) -> dict[str, Any]:
    """Monta um pacote simples com os eventos e um resumo básico da partida."""
    events = get_raw_match_events(match_id)
    teams = sorted(events["team"].dropna().unique().tolist()) if "team" in events else []

    return {
        "match_id": match_id,
        "teams": teams,
        "total_events": int(len(events)),
        "events": events,
    }


def list_players(events: pd.DataFrame) -> list[str]:
    """Retorna os nomes únicos dos jogadores em ordem alfabética."""
    if "player" not in events:
        return []

    return sorted(events["player"].dropna().unique().tolist())


def list_teams(events: pd.DataFrame) -> list[str]:
    """Retorna os times da partida preservando a ordem em que aparecem."""
    if "team" not in events:
        return []

    teams_in_order: list[str] = []
    for team in events["team"].dropna().tolist():
        if team not in teams_in_order:
            teams_in_order.append(team)

    return teams_in_order