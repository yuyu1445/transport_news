# installare le librerie necessarie
# pip install eurostat pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from eurostat import get_data_df

# Impostazioni grafiche
sns.set(style="whitegrid")

def scarica_emissioni_per_modalità(geo="EU27_2020", years=None):
    """
    Scarica da Eurostat le emissioni di CO2 per modalità di trasporto (aria, mare, terra)
    per il geo specificato e gli anni specificati.
    Args:
        geo: codice geografico (es. "EU27_2020", oppure "IT" per Italia)
        years: lista di anni, es. [2010, 2015, 2020]
    Returns:
        DataFrame con colonne: anno, modalità, emissione_CO2
    """
    # Questa è un’ipotesi di nome del dataset — potrebbe cambiare
    # Devi sostituire "TRANSPORT_CO2_BY_MODE" col nome reale del dataset che trovi su Eurostat
    dataset_code = "EC_CO2_TRANSPORT_BY_MODE"
    
    # Scarica i dati
    df = get_data_df(dataset_code, flags=False)
    # Verifica cosa contiene
    # print(df.columns)
    # Probabilmente ci sono colonne tipo: geo, time, unit, mode (modalità), value (emissioni), etc.
    
    # Filtra per 'geo'
    df = df[df['geo'] == geo]
    
    # Filtra per anni se richiesti
    if years is not None:
        df = df[df['time'].isin(years)]
        
    # Filtro modalità di trasporto d'interesse, es:
    modalità_interessate = ["air", "sea", "road", "rail"]  # assicurati che i codici corrispondano
    df = df[df['mode'].isin(modalità_interessate)]
    
    # Converti valori se necessario (unità, scala)
    # es: se unit = "kt_CO2", oppure "MtCO2", normalizzare
    # Supponiamo che value sia già in tonnellate di CO2
    
    # Rinomina per chiarezza
    df = df.rename(columns={"time": "Anno", "mode": "Modalità", "value": "Emissioni_CO2"})
    
    return df

def plot_emissioni(df):
    """
    Disegna un grafico delle emissioni nel tempo per modalità di trasporto.
    """
    plt.figure(figsize=(10,6))
    sns.lineplot(data=df, x="Anno", y="Emissioni_CO2", hue="Modalità", marker="o")
    plt.title("Emissioni CO₂ per modalità di trasporto")
    plt.xlabel("Anno")
    plt.ylabel("Emissioni di CO₂")
    plt.legend(title="Modalità")
    plt.tight_layout()
    plt.show()

def main():
    # Esempio: scarica per EU27_2020 per anni 2000-2022
    years = list(range(2000, 2023))
    df = scarica_emissioni_per_modalità(geo="EU27_2020", years=years)
    if df.empty:
        print("Nessun dato trovato — controlla il nome del dataset, il geo o le modalità.")
    else:
        print(df.head())
        plot_emissioni(df)

if __name__ == "__main__":
    main()
