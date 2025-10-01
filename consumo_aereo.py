# inquinamento_aereo.py
import pandas as pd
import matplotlib.pyplot as plt

def mostra_consumo():
    # Didascalia
    didascalia = (
        "✈️ INQUINAMENTO DA TRASPORTO AEREO - ESEMPIO \n\n"
        "Questo grafico mostra i consumi di carburante del trasporto aereo\n"
        "negli ultimi 5 anni (valori fittizi di esempio).\n\n"
        "ATTENZIONE: sostituisci i dati con valori reali se disponibili."
    )
    print(didascalia)

    # Dati di esempio (sostituisci con valori reali)
    data = {
        "Anno": [2019, 2020, 2021, 2022, 2023],
        "Consumo_carburante": [950000, 600000, 750000, 880000, 910000]  # tonnellate di carburante
    }

    df = pd.DataFrame(data)

    # Mostra tabella in console
    print("\nConsumo carburante da trasporto aereo (esempio):")
    print(df)

    # Grafico lineare
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(df['Anno'], df['Consumo_carburante'], marker='^', color='darkred')
    ax.set_title("Consumo carburante trasporto aereo (ultimi 5 anni)")
    ax.set_xlabel("Anno")
    ax.set_ylabel("Consumo (tonnellate carburante)")
    ax.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)

    plt.tight_layout()
    plt.show()

# Test diretto
if __name__ == "__main__":
    mostra_consumo()
