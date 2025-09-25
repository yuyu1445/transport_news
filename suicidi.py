import pandas as pd
import matplotlib.pyplot as plt

def mostra_suicidi():
    # Didascalia
    didascalia = (
        "SUICIDI MARITTIMI,FERROVIARI,AEREI - ESEMPIO DI RIEPILOGO \n\n"
        "Questo grafico mostra la quantità di incidenti aerei registrati\n"
        "nell'Unione Europea (totale).\n\n"
        "ATTENZIONE: i numeri qui sotto sono di esempio. Sostituiscili con i tuoi dati reali."
    )
    print(didascalia)

    # Dati di esempio (puoi sostituire con valori reali)
    data = {
        "Regione": ["Marittimo", "Ferroviario", "Aereo"],
        "Suicidi": [15, 321, 4,]
    }

    df = pd.DataFrame(data)

    # Mostra tabella dei dati in console
    print("\nDati sui suicidi(esempio):")
    print(df)

    # Grafico a barre
    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(df['Regione'], df['Suicidi'])
    ax.set_title("Suicidi: Marittimo, Ferroviario, Aereo")
    ax.set_ylabel("Numero di suicidi")
    ax.set_ylim(0, max(df['Suicidi']) * 1.15)
    ax.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.7)

    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    plt.show()

# Test diretto
if __name__ == "__main__":
    mostra_suicidi()
