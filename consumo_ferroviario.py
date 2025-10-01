# inquinamento_ferroviario.py
import pandas as pd
import matplotlib.pyplot as plt

def mostra_consumo():
    # Didascalia
    didascalia = (
        "🚆 INQUINAMENTO DA TRASPORTO FERROVIARIO - ESEMPIO \n\n"
        "Questo grafico mostra i consumi di energia del trasporto ferroviario\n"
        "negli ultimi 5 anni (valori fittizi di esempio).\n\n"
        "ATTENZIONE: sostituisci i dati con valori reali se disponibili."
    )
    print(didascalia)

    # Dati di esempio (sostituisci con valori reali)
    data = {
        "Anno": [2019, 2020, 2021, 2022, 2023],
        "Consumo_energia": [400000, 370000, 390000, 385000, 360000]  # MWh (megawattora)
    }

    df = pd.DataFrame(data)

    # Mostra tabella in console
    print("\nConsumo energia da trasporto ferroviario (esempio):")
    print(df)

    # Grafico lineare
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(df['Anno'], df['Consumo_energia'], marker='o', color='green')
    ax.set_title("Consumo energia trasporto ferroviario (ultimi 5 anni)")
    ax.set_xlabel("Anno")
    ax.set_ylabel("Consumo (MWh)")
    ax.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)

    plt.tight_layout()
    plt.show()

# Test diretto
if __name__ == "__main__":
    mostra_consumo()
