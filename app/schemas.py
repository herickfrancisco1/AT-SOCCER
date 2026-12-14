"""Modelos Pydantic de entrada e saída da API (etapa 5)."""

from typing import Literal

from pydantic import BaseModel, Field


class MatchSummaryRequest(BaseModel):
    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")


class MatchSummaryResponse(BaseModel):
    match_id: int
    summary: str


class PlayerProfileRequest(BaseModel):
    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    player_name: str = Field(min_length=1, description="Nome do jogador")


class PlayerProfileResponse(BaseModel):
    player: str
    team: str
    position: str
    minutes_played: int
    passes: int
    completed_passes: int
    pass_accuracy_percent: float
    key_passes: int
    assists: int
    shots: int
    goals: int
    expected_goals: float
    tackles: int
    interceptions: int
    ball_recoveries: int
    fouls_committed: int
    cards: int


class NarrationRequest(BaseModel):
    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    style: Literal["formal", "humorístico", "técnico"] = "formal"


class NarrationResponse(BaseModel):
    match_id: int
    style: str
    narration: str