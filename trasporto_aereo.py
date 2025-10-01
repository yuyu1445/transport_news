# modelli_trasporto_aereo.py

def mostra_modelli_aerei():
    # Didascalia introduttiva
    didascalia = (
        "🌍 MODELLI DI TRASPORTO AEREO EUROPEI \n\n"
        "Questo file elenca i principali modelli di trasporto aereo utilizzati in Europa, "
        "con una breve descrizione di ciascuno.\n"
    )
    print(didascalia)

    # Dizionario con modelli e descrizioni
    modelli = {
        "1. Hub-and-Spoke": 
            "Modello predominante per grandi compagnie (Lufthansa, Air France, KLM). "
            "I voli principali arrivano nei grandi aeroporti hub (Francoforte, Parigi CDG, Amsterdam Schiphol). "
            "Le destinazioni secondarie sono servite da voli feeder. Vantaggio: economie di scala e alta connettività.",

        "2. Point-to-Point": 
            "Tipico di compagnie low-cost (Ryanair, easyJet). Collegamenti diretti tra due aeroporti senza scalo. "
            "Vantaggio: riduce tempi di viaggio e costi operativi; svantaggio: minore flessibilità in caso di cambi.",

        "3. All-Cargo / Cargo Dedicated": 
            "Aeroporti e compagnie specializzate nel trasporto merci (DHL, FedEx Europe). "
            "Spesso integrati con logistica terrestre e marittima per distribuzione intermodale.",

        "4. Regional & Commuter Airlines": 
            "Collegano aeroporti secondari o città piccole a hub principali. "
            "Usano aerei più piccoli (50-100 posti). Fondamentale per connettività regionale e turismo interno.",

        "5. Modello Green Aviation": 
            "Introduzione di aerei elettrici o ibridi su tratte brevi. Uso di carburanti sostenibili (SAF) "
            "per ridurre CO₂ e particolato. Aeroporti con infrastrutture per ricarica elettrica e ottimizzazione energetica.",

        "6. Low-Cost Long-Haul": 
            "Compagnie che offrono voli a basso costo su tratte intercontinentali (es. Norse Atlantic). "
            "Strategia: massimo riempimento, aeroporti secondari per ridurre tasse e tempi di turnaround."
    }

    # Stampa in console
    for titolo, descrizione in modelli.items():
        print(f"{titolo}\n - {descrizione}\n")

# Test diretto
if __name__ == "__main__":
    mostra_modelli_aerei()
