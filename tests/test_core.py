"""Testes das funções principais do projeto (etapa 10)."""

import pytest

from app.events import events_as_text, extract_main_events
from app.narration import narrate_match
from app.player import get_player_profile, list_players


def test_extract_main_events(sample_events):
    main_events = extract_main_events(sample_events)
    details = [event["detail"] for event in main_events]

    assert any("assistência" in detail.lower() for detail in details)
    assert any("gol" in detail.lower() for detail in details)
    assert any("outro jogador" in detail.lower() for detail in details)


def test_events_as_text(sample_events):
    text = events_as_text(extract_main_events(sample_events))

    assert "10'" in text
    assert "Messi" in text


def test_list_players(sample_events):
    assert list_players(sample_events) == [
        "Lionel Andrés Messi Cuccittini"
    ]


def test_player_profile(sample_events, monkeypatch):
    monkeypatch.setattr(
        "app.player.get_raw_match_events",
        lambda match_id: sample_events,
    )

    profile = get_player_profile(
        3869685,
        "Lionel Andrés Messi Cuccittini",
    )

    assert profile["team"] == "Argentina"
    assert profile["passes"] == 1
    assert profile["assists"] == 1
    assert profile["shots"] == 1
    assert profile["goals"] == 1
    assert profile["tackles"] == 1
    assert profile["minutes_played"] == 90


def test_narration_rejects_invalid_style():
    with pytest.raises(ValueError):
        narrate_match(3869685, "engraçado")