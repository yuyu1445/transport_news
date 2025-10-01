# modelli_trasporto_marittimo.py

def mostra_modelli_marittimi():
    # Didascalia introduttiva
    didascalia = (
        "🌍 MODELLI DI TRASPORTO MARITTIMO EUROPEI \n\n"
        "Questo file elenca i principali modelli di trasporto marittimo "
        "utilizzati in Europa, con una breve descrizione per ciascuno.\n"
    )
    print(didascalia)

    # Dizionario con modelli e descrizioni
    modelli = {
        "1. Short Sea Shipping (SSS) – Trasporto marittimo a corto raggio": 
            "Collegamenti tra porti europei, spesso alternativi al trasporto stradale o ferroviario. "
            "Usato per merci containerizzate, rinfuse e Ro-Ro. Riduce congestione e emissioni.",

        "2. Hub & Spoke – Sistema hub portuale": 
            "I grandi porti hub (Rotterdam, Anversa, Amburgo) ricevono navi oceaniche. "
            "Le merci sono smistate con navi feeder più piccole verso porti regionali.",

        "3. Autostrade del Mare (Motorways of the Sea)": 
            "Iniziativa UE per collegamenti marittimi veloci e frequenti come alternativa all’autostrada. "
            "Riduce traffico pesante su gomma, usata per Ro-Ro e container.",

        "4. Trasporto Ro-Ro (Roll-on/Roll-off)": 
            "Navi traghetto che imbarcano camion, rimorchi e auto. "
            "Fondamentale nei collegamenti Europa–UK, Scandinavia e Mediterraneo. "
            "Vantaggio: rapidità di carico/scarico.",

        "5. Trasporto containerizzato (Lo-Lo: Lift-on/Lift-off)": 
            "Carico/scarico con gru di container standard. "
            "Base della logistica intermodale globale. "
            "Porti leader: Rotterdam, Anversa.",

        "6. Modello Green Shipping": 
            "Adozione di navi a basso impatto ambientale (GNL, elettriche, idrogeno). "
            "Porti attrezzati con cold ironing (elettricità da terra). "
            "Obiettivo: riduzione delle emissioni marittime."
    }

    # Stampa in console
    for titolo, descrizione in modelli.items():
        print(f"{titolo}\n - {descrizione}\n")

# Test diretto
if __name__ == "__main__":
    mostra_modelli_marittimi()
