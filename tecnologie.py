# tecnologie_descrizioni.py

def mostra_tecnologie():
    # Didascalia
    didascalia = (
        "🌍 TECNOLOGIE NEI TRASPORTI (Marittimi, Aerei, Ferroviari) \n\n"
        "Questo file elenca alcune delle tecnologie innovative nei diversi settori "
        "dei trasporti europei, con una breve descrizione. \n\n"
        "ATTENZIONE: queste sono descrizioni generiche, da integrare con dati reali."
    )
    print(didascalia)

    # Tecnologie per settore
    tecnologie = {
        "🚢 Trasporto marittimo": [
            "⚡ Navi elettriche ibride → uso di batterie per ridurre l’uso di carburante fossile.",
            "🛢️ Carburanti alternativi (GNL, biocarburanti, metanolo verde) → minori emissioni di CO2 e NOx.",
            "🌐 Ottimizzazione digitale delle rotte → software che riduce i consumi scegliendo percorsi più efficienti."
        ],
        "✈️ Trasporto aereo": [
            "🌱 Aerei a biocarburanti → uso di combustibili sostenibili (SAF) per abbattere le emissioni.",
            "💧 Aerei a idrogeno (in sviluppo) → zero emissioni dirette di CO2, solo vapore acqueo.",
            "🛠️ Miglioramenti aerodinamici e motori → riduzione dei consumi del 10–15%."
        ],
        "🚆 Trasporto ferroviario": [
            "🔌 Treni elettrici ad alta velocità → efficienza energetica e zero emissioni dirette.",
            "💧 Treni a idrogeno → alternativa elettrica dove non esiste rete ferroviaria elettrificata.",
            "📡 Sistemi digitali ERTMS → segnalamento intelligente che migliora sicurezza e fluidità."
        ]
    }

    # Stampa le sezioni
    for settore, lista in tecnologie.items():
        print(f"\n{settore}:")
        for t in lista:
            print(f" - {t}")

# Test diretto
if __name__ == "__main__":
    mostra_tecnologie()
