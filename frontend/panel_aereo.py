import panel as pn
import pandas as pd
import plotly.express as px
from backend.routes import aereo

pn.extension("plotly")

# API call
response = aereo("GET", "/incidenti_aerei/")
if response and response.status_code == 200:
    data = response.json()
    df = pd.DataFrame(data)
else:
    df = pd.DataFrame([])

# Widget di filtro
country_filter = pn.widgets.MultiSelect(name="Seleziona Paesi", options=sorted(df["country"].unique()), value=["Italia"])
type_filter = pn.widgets.MultiSelect(name="Tipo di vittima", options=sorted(df["type"].unique()), value=["infortuni"])
year_filter = pn.widgets.MultiSelect(name="Anni", options=sorted(df["year"].unique()), value=[2020, 2021, 2022])
value_filter = pn.widgets.MultiSelect(name="Numero", options=sorted(df["value"].unique()), value=[1])

# Funzione per aggiornare grafico
@pn.depends(country_filter, type_filter, year_filter, value_filter)
def update_plot(countries, types, years, values):
    if df.empty:
        return pn.pane.Markdown("❌ Nessun dato disponibile.", style={"color": "red"})

    filtered = df[
        (df["country"].isin(countries)) &
        (df["type"].isin(types)) &
        (df["year"].isin(years)) &
        (df["value"].isin(values))
    ]

    if filtered.empty:
        return pn.pane.Markdown("⚠️ Nessun dato per i filtri selezionati.", style={"color": "orange"})

    fig = px.line(
        filtered,
        x="year",
        y="count",
        color="country",
        line_group="type",
        markers=True,
        title="Andamento incidenti per anno, paese e tipo"
    )
    return pn.pane.Plotly(fig, config={"responsive": True})

# Layout
dashboard = pn.Column(
    "# 📊 Statistiche Incidenti",
    pn.Row(pn.Column(country_filter, type_filter, year_filter, value_filter), update_plot)
)

dashboard.servable()
