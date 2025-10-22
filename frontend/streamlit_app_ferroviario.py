import pandas as pd
import plotly.express as px
from backend.routes import ferroviario
import streamlit as st

st.header("📊 Statistiche Incidenti")

# Chiamata all'API per ottenere i dati degli incidenti
response = ferroviario("GET", "/incidenti_ferroviari/")
if response and response.status_code == 200:
    data = response.json()
    if data:
        df = pd.DataFrame(data)

        st.dataframe(df)  # mostra i dati grezzi

        # Filtri
        countries = st.multiselect("Seleziona Paesi", sorted(df["country"].unique()), default=["Italia"])
        types = st.multiselect("Tipo di incidente", sorted(df["type"].unique()), default=["collisioni"])
        years = st.multiselect("Anni", sorted(df["year"].unique()), default=[2020, 2021, 2022])
        values= st.multiselect("Numero", sorted(df["value"].unique()), default=[1])

        filtered = df[
            (df["country"].isin(countries)) &
            (df["type"].isin(types)) &
            (df["year"].isin(years)) &
            (df["value"].isin(values)) 
        ]

        # Grafico
        fig = px.line(
            filtered,
            x="year",
            y="count",
            color="country",
            line_group="type",
            markers=True,
            title="Andamento incidenti per anno, paese e tipo"
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Nessun dato sugli incidenti disponibile.")
else:
    st.error("Errore nel recupero dei dati dagli incidenti.")
