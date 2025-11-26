import streamlit as st
import pandas as pd
import plotly.express as px
import requests

API_BASE = "http://backend:8000"

ENDPOINTS = {
    "Incidenti Aerei ✈️": f"{API_BASE}/incidenti-aerei/",
    "Incidenti Ferroviari 🚂": f"{API_BASE}/incidenti-ferroviari/",
    "Incidenti Marittimi 🚢": f"{API_BASE}/incidenti-marittimi/",
}

COLORS = {
    "Incidenti Aerei ✈️": "#1f77b4",
    "Incidenti Ferroviari 🚂": "#ff7f0e",
    "Incidenti Marittimi 🚢": "#2ca02c",
}

# ===========================
# FUNZIONE UNIVERSALE LOAD DATA
# ===========================
@st.cache_data(show_spinner=False)
def load_data(url: str) -> pd.DataFrame:
    try:
        r = requests.get(url, timeout=3)
        r.raise_for_status()
        data = r.json()

        # Se è lista → ok
        if isinstance(data, list):
            df = pd.DataFrame(data)
        # Se è dict → prova a trovare la lista più logica
        elif isinstance(data, dict):
            # cerca chiave con lista
            list_found = None
            for k, v in data.items():
                if isinstance(v, list):
                    list_found = v
                    break
            if list_found is not None:
                df = pd.DataFrame(list_found)
            else:
                # dict singolo → trasformo in lista di 1 elemento
                df = pd.DataFrame([data])
        else:
            df = pd.DataFrame()

        # Rinominare colonne se esistono (nomi espliciti per evitare confusione)
        rename_map = {
            "tipo_di_vittima": "victim_type",
            "tipo_di_incidente": "incident_type",
            "paese": "country",
            "anno": "year",
            "numero": "value",
        }
        df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

        return df

    except:
        return pd.DataFrame()

# ===========================
# STREAMLIT CONFIG
# ===========================
st.set_page_config(page_title="Transport News Dashboard", layout="wide")
st.sidebar.title("📊 Menu Navigazione")

page = st.sidebar.radio(
    "Seleziona la pagina",
    ["🏠 Home", "✈️ Aerei", "🚂 Ferroviari", "🚢 Marittimi", "📊 Confronto"]
)

# ===========================
# HOME PAGE
# ===========================
if page == "🏠 Home":
    st.title("🏠 Transport News Dashboard")
    st.subheader("Chi siamo")
    st.write("""
    Benvenuto nella dashboard dedicata agli incidenti di trasporto.
    Qui puoi esplorare dati su incidenti aerei, ferroviari e marittimi.
    """)

    # Immagine HTML/CSS locale
    st.markdown("""
        <div style="width:100%; text-align:center; padding:20px;">
            <div style="
                width:100%;
                max-width:800px;
                margin:auto;
                border-radius:20px;
                padding:40px;
                background:linear-gradient(135deg, #1f77b4, #2ca02c);
                color:white;
                font-size:28px;
                font-weight:bold;
                box-shadow:0 4px 20px rgba(0,0,0,0.3);
            ">
                Transport Safety Dashboard
            </div>
        </div>
    """, unsafe_allow_html=True)

# ===========================
# FUNZIONE GENERICA PER SETTORE
# ===========================
def display_sector(sector_name: str):
    st.header(sector_name)

    df = load_data(ENDPOINTS[sector_name])

    if df.empty:
        st.warning("⚠️ Nessun dato disponibile per questo settore.")
        return

    # Filtri
    st.sidebar.subheader(f"Filtri {sector_name}")
    country_list = df["country"].dropna().unique().tolist() if "country" in df else []
    year_list = sorted(df["year"].dropna().unique().tolist()) if "year" in df else []

    # Colonna e label per il filtro tipo, variabile per settore
    type_column = None
    type_label = "Tipo"
    if sector_name in ("Incidenti Aerei ✈️", "Incidenti Marittimi 🚢") and "victim_type" in df:
        type_column = "victim_type"
        type_label = "Tipo di vittima"
    elif sector_name == "Incidenti Ferroviari 🚂" and "incident_type" in df:
        type_column = "incident_type"
        type_label = "Tipo di incidente"
    else:
        # fallback nel caso cambi lo schema
        for candidate in ("incident_type", "victim_type", "type"):
            if candidate in df:
                type_column = candidate
                break

    type_list = (
        df[type_column].dropna().unique().tolist() if type_column and type_column in df else []
    )

    countries = st.sidebar.multiselect("Paesi", country_list, default=country_list[:3])
    types = st.sidebar.multiselect(type_label, type_list, default=type_list[:1])
    years = st.sidebar.multiselect("Anni", year_list, default=year_list[-5:] if len(year_list) >= 5 else year_list)

    df_filtered = df.copy()
    if country_list:
        df_filtered = df_filtered[df_filtered["country"].isin(countries)]
    if type_list and type_column:
        df_filtered = df_filtered[df_filtered[type_column].isin(types)]
    if year_list:
        df_filtered = df_filtered[df_filtered["year"].isin(years)]

    st.subheader("📄 Dati Filtrati")
    display_df = df_filtered.rename(
        columns={
            "victim_type": "tipo_di_vittima",
            "incident_type": "tipo_di_incidente",
        }
    )
    st.dataframe(display_df, use_container_width=True)

    if not df_filtered.empty:
        st.subheader("📈 Andamento nel Tempo")
        fig = px.line(
            df_filtered,
            x="year",
            y="value",
            color="country" if "country" in df_filtered else None,
            markers=True,
            title=f"Andamento {sector_name}",
            color_discrete_sequence=[COLORS[sector_name]],
        )
        st.plotly_chart(fig, use_container_width=True)

# ===========================
# PAGINE DATI
# ===========================
if page == "✈️ Aerei":
    display_sector("Incidenti Aerei ✈️")
elif page == "🚂 Ferroviari":
    display_sector("Incidenti Ferroviari 🚂")
elif page == "🚢 Marittimi":
    display_sector("Incidenti Marittimi 🚢")

    # ===========================
# PAGINA CONFRONTO
# ===========================

if page == "📊 Confronto":
    st.header("📊 Confronto Settori di Trasporto")

    # Carica tutti i dati
    dfs = []
    for name, url in ENDPOINTS.items():
        df_temp = load_data(url)
        if not df_temp.empty:
            df_temp["sector"] = name
            dfs.append(df_temp)

    if not dfs:
        st.info("Nessun dato per il confronto.")
    else:
        df_all = pd.concat(dfs, ignore_index=True)

        st.subheader("📄 Dati Combinati")
        st.dataframe(df_all, use_container_width=True)

        # ===========================
        # FILTRI INTERATTIVI
        # ===========================
        st.sidebar.subheader("Filtri Confronto")

        # Lista univoca di paesi e anni presenti in tutti i dataset
        country_list = df_all["country"].dropna().unique().tolist() if "country" in df_all.columns else []
        year_list = sorted(df_all["year"].dropna().unique().tolist()) if "year" in df_all.columns else []

        # Widget filtro
        selected_countries = st.sidebar.multiselect("Paesi", country_list, default=country_list[:3])
        selected_years = st.sidebar.multiselect("Anni", year_list, default=year_list[-5:] if len(year_list) >= 5 else year_list)

        # Applica filtri
        df_filtered = df_all.copy()
        if country_list:
            df_filtered = df_filtered[df_filtered["country"].isin(selected_countries)]
        if year_list:
            df_filtered = df_filtered[df_filtered["year"].isin(selected_years)]

        # ===========================
        # GRAFICO LINEARE COMPARATIVO
        # ===========================
        st.subheader("📈 Andamento Comparativo per Paese e Settore")

        if not df_filtered.empty:
            fig = px.line(
                df_filtered,
                x="year",
                y="value",
                color="sector",
                line_group="country",  # ogni paese ha una linea separata
                markers=True,
                title="Confronto tra tutti i settori per Paese e Anno",
                color_discrete_map=COLORS,
                hover_data=["country", "sector", "value"]
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("⚠️ Nessun dato disponibile per i filtri selezionati.")
