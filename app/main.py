"""API FastAPI do TP de Futebas (etapa 5)."""

from fastapi import FastAPI, HTTPException
from app.agent import ask_agent
from app.narration import narrate_match
from app.player import get_player_profile
from app.schemas import (
    MatchSummaryRequest,
    MatchSummaryResponse,
    NarrationRequest,
    NarrationResponse,
    PlayerProfileRequest,
    PlayerProfileResponse,
)
from app.summary import summarize_match

app = FastAPI(
    title="TP de Futebas",
    description="Análise de partidas de futebol com StatsBomb e LLM do Groq.",
    version="0.1.0",
)


@app.get("/")
def health_check() -> dict:
    """Verifica se a API está no ar."""
    return {"status": "ok", "app": "TP de Futebas"}


@app.post("/match_summary", response_model=MatchSummaryResponse)
def match_summary(request: MatchSummaryRequest) -> MatchSummaryResponse:
    """Gera a sumarização textual dos eventos principais da partida."""
    try:
        summary = summarize_match(request.match_id)
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    return MatchSummaryResponse(match_id=request.match_id, summary=summary)


@app.post("/player_profile", response_model=PlayerProfileResponse)
def player_profile(request: PlayerProfileRequest) -> PlayerProfileResponse:
    """Retorna o perfil estatístico de um jogador na partida."""
    try:
        profile = get_player_profile(request.match_id, request.player_name)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return PlayerProfileResponse(**profile)


@app.post("/narration", response_model=NarrationResponse)
def narration(request: NarrationRequest) -> NarrationResponse:
    """Gera a narração personalizada da partida."""
    try:
        text = narrate_match(request.match_id, request.style)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    return NarrationResponse(
        match_id=request.match_id,
        style=request.style,
        narration=text,
    )@app.post("/narration", response_model=NarrationResponse)
def narration(request: NarrationRequest) -> NarrationResponse:
    """Gera a narração personalizada da partida."""
    try:
        text = narrate_match(request.match_id, request.style)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    return NarrationResponse(
        match_id=request.match_id,
        style=request.style,
        narration=text,
    )