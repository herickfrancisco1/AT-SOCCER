"""Conexão com o LLM do Groq (etapa 3).

A chave fica no arquivo .env local e nunca sobe para o GitHub.
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq

load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-120b"


def get_llm() -> ChatGroq:
    """Cria o cliente do Groq usando as configurações do .env."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY não encontrada. Copie .env.example para .env "
            "e coloque sua chave do Groq nele."
        )

    model = os.getenv("GROQ_MODEL", DEFAULT_MODEL)
    return ChatGroq(model=model, api_key=api_key, temperature=0.2)


def ask_llm(system_prompt: str, user_prompt: str) -> str:
    """Envia um prompt ao Groq e retorna a resposta em texto."""
    llm = get_llm()
    response = llm.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
    )
    return str(response.content)