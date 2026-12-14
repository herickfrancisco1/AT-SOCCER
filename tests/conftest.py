"""Dados e clientes compartilhados pelos testes (etapa 10)."""

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def sample_events() -> pd.DataFrame:
    """Eventos falsos com as colunas usadas pelo projeto."""
    return pd.DataFrame(
        [
            {
                "period": 1,
                "minute": 10,
                "second": 0,
                "team": "Argentina",
                "player": "Lionel Andrés Messi Cuccittini",
                "position": "Right Wing",
                "type": "Pass",
                "pass_outcome": None,
                "pass_goal_assist": True,
                "pass_shot_assist": True,
                "shot_outcome": None,
                "shot_statsbomb_xg": None,
                "duel_type": None,
                "foul_committed_card": None,
                "bad_behaviour_card": None,
                "substitution_replacement": None,
            },
            {
                "period": 1,
                "minute": 20,
                "second": 0,
                "team": "Argentina",
                "player": "Lionel Andrés Messi Cuccittini",
                "position": "Right Wing",
                "type": "Shot",
                "pass_outcome": None,
                "pass_goal_assist": False,
                "pass_shot_assist": False,
                "shot_outcome": "Goal",
                "shot_statsbomb_xg": 0.5,
                "duel_type": None,
                "foul_committed_card": None,
                "bad_behaviour_card": None,
                "substitution_replacement": None,
            },
            {
                "period": 2,
                "minute": 60,
                "second": 0,
                "team": "Argentina",
                "player": "Lionel Andrés Messi Cuccittini",
                "position": "Right Wing",
                "type": "Duel",
                "pass_outcome": None,
                "pass_goal_assist": False,
                "pass_shot_assist": False,
                "shot_outcome": None,
                "shot_statsbomb_xg": None,
                "duel_type": "Tackle",
                "foul_committed_card": None,
                "bad_behaviour_card": None,
                "substitution_replacement": None,
            },
            {
                "period": 2,
                "minute": 90,
                "second": 0,
                "team": "Argentina",
                "player": "Lionel Andrés Messi Cuccittini",
                "position": "Right Wing",
                "type": "Substitution",
                "pass_outcome": None,
                "pass_goal_assist": False,
                "pass_shot_assist": False,
                "shot_outcome": None,
                "shot_statsbomb_xg": None,
                "duel_type": None,
                "foul_committed_card": None,
                "bad_behaviour_card": None,
                "substitution_replacement": "Outro Jogador",
            },
        ]
    )


@pytest.fixture
def client() -> TestClient:
    """Cliente HTTP para testar a FastAPI sem subir servidor."""
    return TestClient(app)