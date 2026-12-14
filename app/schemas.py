class AgentRequest(BaseModel):
    match_id: int = Field(gt=0, description="ID da partida no StatsBomb")
    question: str = Field(min_length=1, description="Pergunta sobre a partida")


class AgentResponse(BaseModel):
    match_id: int
    question: str
    answer: str

    @app.post("/ask_agent", response_model=AgentResponse)
def ask_agent_endpoint(request: AgentRequest) -> AgentResponse:
    """Responde perguntas sobre a partida com o agente ReAct."""
    try:
        answer = ask_agent(request.match_id, request.question)
    except Exception as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    return AgentResponse(
        match_id=request.match_id,
        question=request.question,
        answer=answer,
    )

