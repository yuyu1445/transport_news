import matplotlib.pyplot as plt

# ====== Funzione per mostrare dati e grafico ======
def mostra_info(trasporto):
    if trasporto == "Marittimo":
        print("\n🚢 Trasporto Marittimo")
        print("- Impatto ambientale: emissioni di CO2 relativamente alte, rischio di sversamenti in mare")
        print("- Incidenti: possibili collisioni o naufragi, danni ambientali significativi\n")
        # Dati fittizi
        emissioni = [5000, 5200, 5100]  # ton CO2 negli ultimi 3 anni
        incidenti = [20, 22, 19]        # numero di incidenti
    elif trasporto == "Ferroviario":
        print("\n🚆 Trasporto Ferroviario")
        print("- Impatto ambientale: emissioni moderate, generalmente più ecologico del trasporto su strada")
        print("- Incidenti: deragliamenti o collisioni, impatto locale su infrastrutture e ambiente\n")
        emissioni = [2000, 2100, 2050]
        incidenti = [415, 764, 1116]
    elif trasporto == "Aereo":
        print("\n✈️ Trasporto Aereo")
        print("- Impatto ambientale: emissioni di CO2 elevate, contribuisce al cambiamento climatico")
        print("- Incidenti: rari ma gravi, rischio ambientale limitato al luogo dell’incidente\n")
        emissioni = [3000, 3200, 3100]
        incidenti = [10, 9, 11]
    else:
        print("Scelta non valida!\n")
        return
    
    # Grafico linee: emissioni vs incidenti
    anni = ["2021", "2022", "2023"]
    plt.figure(figsize=(7,5))
    plt.plot(anni, emissioni, marker="o", label="Emissioni CO2", color="green")
    plt.plot(anni, incidenti, marker="o", label="Incidenti", color="red")
    plt.title(f"Dati ambientali e incidenti - {trasporto}")
    plt.xlabel("Anno")
    plt.ylabel("Valore")
    plt.legend()
    plt.grid(True)
    plt.show()

# ====== Menù interattivo ======
while True:
    print("===== Menù Trasporti =====")
    print("1. Marittimo")
    print("2. Ferroviario")
    print("3. Aereo")
    print("0. Esci")
    
    scelta = input("Seleziona il tipo di trasporto (0-3): ")
    
    if scelta == "1":
        mostra_info("Marittimo")
    elif scelta == "2":
        mostra_info("Ferroviario")
    elif scelta == "3":
        mostra_info("Aereo")
    elif scelta == "0":
        print("Uscita dal programma.")
        break
    else:
        print("Scelta non valida, riprova!\n")

        #ciao
