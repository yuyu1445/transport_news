# incidenti_aerei.py
import pandas as pd
import matplotlib.pyplot as plt

def mostra_incidenti():
    # Didascalia
    didascalia = (
        "✈ INCIDENTI AEREI - ESEMPIO DI RIEPILOGO ✈\n\n"
        "Questo grafico mostra la quantità di incidenti aerei registrati\n"
        "nell'Unione Europea (totale) e, affiancati, i dati per Italia, Germania e Francia.\n\n"
        "ATTENZIONE: i numeri qui sotto sono di esempio. Sostituiscili con i tuoi dati reali."
    )
    print(didascalia)

    # Dati di esempio (puoi sostituire con valori reali)
    data = {
        "Regione": ["Unione Europea (totale)", "Italia", "Germania", "Francia"],
        "Incidenti": [18, 0, 2, 4]
    }

    df = pd.DataFrame(data)

    # Mostra tabella dei dati in console
    print("\nDati sugli incidenti aerei (esempio):")
    print(df)

    # Grafico a barre
    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(df['Regione'], df['Incidenti'])
    ax.set_title("Incidenti aerei: UE (totale) vs Italia, Germania, Francia")
    ax.set_ylabel("Numero di incidenti")
    ax.set_ylim(0, max(df['Incidenti']) * 1.15)
    ax.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.7)

    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    plt.show()

# Test diretto
if __name__ == "__main__":
    mostra_incidenti()
