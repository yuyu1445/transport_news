# modelli_trasporto_ferroviario.py

def mostra_modelli_ferroviari():
    # Didascalia introduttiva
    didascalia = (
        "🌍 MODELLI DI TRASPORTO FERROVIARIO EUROPEI \n\n"
        "Questo file elenca i principali modelli di trasporto ferroviario utilizzati in Europa, "
        "con una breve descrizione di ciascuno.\n"
    )
    print(didascalia)

    # Dizionario con modelli e descrizioni
    modelli = {
        "1. Alta Velocità (High-Speed Rail, HSR)":
            "Collegamenti rapidi tra grandi città (es. Parigi–Lione, Madrid–Barcellona, Roma–Milano). "
            "Velocità tipica: 250–350 km/h. Riduce tempi di viaggio ed è alternativa competitiva all’aereo.",

        "2. Intercity / Long-Distance Rail":
            "Treni intercity che collegano grandi e medie città, non necessariamente ad alta velocità. "
            "Buona capacità passeggeri e integrazione con trasporto regionale e urbano.",

        "3. Trasporto Regionale / Commuter":
            "Treni locali che collegano città e centri abitati vicini. Frequenza elevata e fermate multiple. "
            "Esempi: S-Bahn in Germania, RER a Parigi, Trenord in Lombardia.",

        "4. Ferrovia Merci / Cargo Rail":
            "Trasporto merci su rotaia, spesso intermodale (container, semirimorchi su piattaforma ferroviaria – RoLa). "
            "Integra porti e hub logistici. Maggiore efficienza energetica e minori emissioni rispetto al trasporto su gomma.",

        "5. Treni a idrogeno e elettrici":
            "Innovazione verde per linee non elettrificate o sostituzione di motori diesel. "
            "Treni a idrogeno: zero emissioni locali tramite celle a combustibile. "
            "Treni elettrici: alta efficienza energetica, ampio utilizzo in Europa.",

        "6. Modello Intermodale":
            "Combinazione di treni con altri mezzi di trasporto (autobus, tram, nave). "
            "Favorisce mobilità sostenibile e riduce l’uso dell’auto privata."
    }

    # Stampa in console
    for titolo, descrizione in modelli.items():
        print(f"{titolo}\n - {descrizione}\n")

# Test diretto
if __name__ == "__main__":
    mostra_modelli_ferroviari()
