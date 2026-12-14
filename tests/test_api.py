
"""Testes dos endpoints da FastAPI (etapa 10)."""


def test_health_check(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_match_summary(client, monkeypatch):
    monkeypatch.setattr(
        "app.main.summarize_match",
        lambda match_id: "Resumo de teste da partida.",
    )

    response = client.post(
        "/match_summary",
        json={"match_id": 3869685},
    )

    assert response.status_code == 200
    assert response.json()["summary"] == "Resumo de teste da partida."


def test_player_profile(client, monkeypatch):
    fake_profile = {
        "player": "Lionel Andrés Messi Cuccittini",
        "team": "Argentina",
        "position": "Right Wing",
        "minutes_played": 124,
        "passes": 60,
        "completed_passes": 49,
        "pass_accuracy_percent": 81.7,
        "key_passes": 2,
        "assists": 0,
        "shots": 6,
        "goals": 3,
        "expected_goals": 2.24,
        "tackles": 2,
        "interceptions": 0,
        "ball_recoveries": 7,
        "fouls_committed": 2,
        "cards": 0,
    }
    monkeypatch.setattr(
        "app.main.get_player_profile",
        lambda match_id, player_name: fake_profile,
    )

    response = client.post(
        "/player_profile",
        json={
            "match_id": 3869685,
            "player_name": "Lionel Andrés Messi Cuccittini",
        },
    )

    assert response.status_code == 200
    assert response.json()["goals"] == 3


def test_narration(client, monkeypatch):
    monkeypatch.setattr(
        "app.main.narrate_match",
        lambda match_id, style: "Narração de teste.",
    )

    response = client.post(
        "/narration",
        json={"match_id": 3869685, "style": "formal"},
    )

    assert response.status_code == 200
    assert response.json()["narration"] == "Narração de teste."


def test_ask_agent(client, monkeypatch):
    monkeypatch.setattr(
        "app.main.ask_agent",
        lambda match_id, question: "Enzo Fernandez, com 94 passes.",
    )

    response = client.post(
        "/ask_agent",
        json={
            "match_id": 3869685,
            "question": "Quem deu mais passes na partida?",
        },
    )

    assert response.status_code == 200
    assert "Enzo Fernandez" in response.json()["answer"]