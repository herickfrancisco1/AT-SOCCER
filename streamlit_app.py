"""Interface Streamlit inicial do TP de Futebas (etapa 7)."""

import pandas as pd
import streamlit as st
from app.agent import ask_agent
from app.data import get_raw_match_events
from app.events import extract_main_events
from app.narration import narrate_match
from app.player import get_player_profile, list_players
from app.summary import summarize_match

st.set_page_config(page_title="TP de Futebas", page_icon="⚽", layout="wide")
st.title("TP de Futebas")
st.write("Análise de partidas de futebol com StatsBomb e LLM do Groq.")


@st.cache_data(show_spinner=False)
def load_events(match_id: int) -> pd.DataFrame:
    """Busca os eventos da partida e guarda em cache."""
    return get_raw_match_events(match_id)


match_id = st.sidebar.number_input(
    "ID da partida no StatsBomb",
    min_value=1,
    value=3869685,
    step=1,
)

if st.sidebar.button("Carregar partida", type="primary"):
    with st.spinner("Buscando eventos da partida..."):
        st.session_state["match_id"] = int(match_id)
        st.session_state["events"] = load_events(int(match_id))

if "events" not in st.session_state:
    st.info("Informe o ID da partida na barra lateral e clique em Carregar partida.")
    st.stop()

events = st.session_state["events"]
current_match_id = st.session_state["match_id"]
st.success(f"Partida {current_match_id} carregada com {len(events)} eventos.")

tab_events, tab_summary, tab_player, tab_narration, tab_agent = st.tabs(
    ["Eventos principais", "Resumo", "Perfil do jogador", "Narração", "Agente"]
)

with tab_events:
    main_events = extract_main_events(events)
    st.dataframe(pd.DataFrame(main_events), use_container_width=True)

with tab_summary:
    if st.button("Gerar resumo com o Groq"):
        with st.spinner("Gerando resumo..."):
            st.write(summarize_match(current_match_id))

with tab_player:
    player_name = st.selectbox("Jogador", list_players(events))
    if st.button("Ver perfil"):
        with st.spinner("Calculando estatísticas..."):
            profile = get_player_profile(current_match_id, player_name)
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Minutos", profile["minutes_played"])
        col2.metric("Passes", profile["passes"])
        col3.metric("Finalizações", profile["shots"])
        col4.metric("Gols", profile["goals"])
        st.json(profile)

with tab_narration:
    style = st.selectbox(
        "Estilo de narração",
        ["formal", "humorístico", "técnico"],
    )
    if st.button("Gerar narração"):
        with st.spinner("Narrando a partida..."):
            st.write(narrate_match(current_match_id, style))

with tab_agent:
    question = st.text_input(
        "Pergunte sobre a partida",
        value="Quem deu mais passes na partida?",
    )
    if st.button("Perguntar ao agente"):
        with st.spinner("O agente está consultando os dados..."):
            st.write(ask_agent(current_match_id, question))