# inquinamento.py
import pandas as pd
import matplotlib.pyplot as plt

def mostra_inquinamento():
    # Didascalia
    didascalia = (
        "🌍 INQUINAMENTO DA TRASPORTO FERROVIARIO - ESEMPIO \n\n"
        "Questo grafico mostra le emissioni di CO2 del trasporto ferroviario\n"
        "negli ultimi 5 anni (valori fittizi di esempio).\n\n"
        "ATTENZIONE: sostituisci i dati con valori reali se disponibili."
    )
    print(didascalia)

    # Dati di esempio (sostituisci con valori reali)
    data = {
        "Anno": [2019, 2020, 2021, 2022, 2023],
        "Emissioni_CO2": [300000, 350000, 285000, 298000, 220000]  # tonnellate
    }

    df = pd.DataFrame(data)

    # Mostra tabella in console
    print("\nEmissioni da trasporto ferroviario (esempio):")
    print(df)

    # Grafico lineare
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(df['Anno'], df['Emissioni_CO2'], marker='o')
    ax.set_title("Emissioni CO2 dal trasporto ferroviario (ultimi 5 anni)")
    ax.set_xlabel("Anno")
    ax.set_ylabel("Emissioni (tonnellate CO2)")
    ax.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)

    plt.tight_layout()
    plt.show()

# Test diretto
if __name__ == "__main__":
    mostra_inquinamento()
