"""Interface Streamlit inicial do TP de Futebas (etapa 7)."""

import pandas as pd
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

(
    tab_events,
    tab_summary,
    tab_player,
    tab_narration,
    tab_agent,
    tab_stats,
    tab_compare,
) = st.tabs(
    [
        "Eventos principais",
        "Resumo",
        "Perfil do jogador",
        "Narração",
        "Agente",
        "Estatísticas",
        "Comparação",
    ]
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

with tab_stats:
    st.subheader("Filtros de eventos")

    teams = ["Todos"] + sorted(events["team"].dropna().unique().tolist())
    selected_team = st.selectbox("Time", teams)

    periods = ["Todos", 1, 2, 3, 4]
    selected_period = st.selectbox(
        "Período",
        periods,
        format_func=lambda value: (
            "Todos" if value == "Todos" else f"{value}º período"
        ),
    )

    event_types = ["Todos"] + sorted(events["type"].dropna().unique().tolist())
    selected_type = st.selectbox("Tipo de evento", event_types)

    filtered = events.copy()
    if selected_team != "Todos":
        filtered = filtered[filtered["team"] == selected_team]
    if selected_period != "Todos":
        filtered = filtered[filtered["period"] == selected_period]
    if selected_type != "Todos":
        filtered = filtered[filtered["type"] == selected_type]

    st.write(f"{len(filtered)} eventos encontrados.")
    columns = [
        column
        for column in ["period", "minute", "second", "team", "player", "type"]
        if column in filtered.columns
    ]
    st.dataframe(filtered[columns], use_container_width=True)

    st.subheader("Jogadores com mais passes")
    passes = events[events["type"] == "Pass"]["player"].value_counts().head(10)
    st.bar_chart(passes)

    st.subheader("Jogadores com mais finalizações")
    shots = events[events["type"] == "Shot"]["player"].value_counts().head(10)
    st.bar_chart(shots)

    st.subheader("Eventos por tipo")
    st.bar_chart(events["type"].value_counts().head(10))

with tab_compare:
    st.subheader("Comparar jogadores")

    players = list_players(events)
    col_a, col_b = st.columns(2)
    with col_a:
        player_a = st.selectbox("Jogador A", players, key="player_a")
    with col_b:
        player_b = st.selectbox(
            "Jogador B",
            players,
            index=1 if len(players) > 1 else 0,
            key="player_b",
        )

    if st.button("Comparar"):
        profile_a = get_player_profile(current_match_id, player_a)
        profile_b = get_player_profile(current_match_id, player_b)

        comparison = pd.DataFrame(
            {
                "Estatística": [
                    "Minutos jogados",
                    "Passes",
                    "Passes completos",
                    "Precisão de passes (%)",
                    "Passes-chave",
                    "Assistências",
                    "Finalizações",
                    "Gols",
                    "xG",
                    "Desarmes",
                    "Interceptações",
                    "Recuperações de bola",
                    "Faltas cometidas",
                    "Cartões",
                ],
                player_a: [
                    profile_a["minutes_played"],
                    profile_a["passes"],
                    profile_a["completed_passes"],
                    profile_a["pass_accuracy_percent"],
                    profile_a["key_passes"],
                    profile_a["assists"],
                    profile_a["shots"],
                    profile_a["goals"],
                    profile_a["expected_goals"],
                    profile_a["tackles"],
                    profile_a["interceptions"],
                    profile_a["ball_recoveries"],
                    profile_a["fouls_committed"],
                    profile_a["cards"],
                ],
                player_b: [
                    profile_b["minutes_played"],
                    profile_b["passes"],
                    profile_b["completed_passes"],
                    profile_b["pass_accuracy_percent"],
                    profile_b["key_passes"],
                    profile_b["assists"],
                    profile_b["shots"],
                    profile_b["goals"],
                    profile_b["expected_goals"],
                    profile_b["tackles"],
                    profile_b["interceptions"],
                    profile_b["ball_recoveries"],
                    profile_b["fouls_committed"],
                    profile_b["cards"],
                ],
            }
        )
        st.dataframe(comparison, use_container_width=True, hide_index=True)
        st.bar_chart(comparison.set_index("Estatística"))