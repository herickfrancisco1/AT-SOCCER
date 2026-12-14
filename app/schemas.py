"""Modelos Pydantic de entrada e saída da API."""

from typing import Literal

from pydantic import BaseModel, Field


class MatchSummaryRequest(BaseModel):
    """Pedido de sumarização de uma partida (etapa 5)."""

    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")


class MatchSummaryResponse(BaseModel):
    """Resposta com o resumo gerado pelo LLM (etapa 5)."""

    match_id: int
    summary: str


class PlayerProfileRequest(BaseModel):
    """Pedido de perfil estatístico de um jogador (etapa 5)."""

    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    player_name: str = Field(
        min_length=1,
        description="Nome completo do jogador",
    )


class PlayerProfileResponse(BaseModel):
    """Perfil estatístico do jogador na partida (etapas 4 e 5)."""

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
    """Pedido de narração personalizada (etapa 6)."""

    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    style: Literal["formal", "humorístico", "técnico"] = Field(
        description="Estilo da narração",
    )


class NarrationResponse(BaseModel):
    """Resposta com a narração gerada pelo LLM (etapa 6)."""

    match_id: int
    style: str
    narration: str


class AgentRequest(BaseModel):
    """Pergunta para o agente ReAct (etapa 8)."""

    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    question: str = Field(
        min_length=1,
        description="Pergunta sobre a partida",
    )


class AgentResponse(BaseModel):
    """Resposta do agente ReAct (etapa 8)."""

    match_id: int
    question: str
    answer: str