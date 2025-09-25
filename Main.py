# trasporti.py
import matplotlib.pyplot as plt
from marittimo import menù_categorie  # import del menù secondario
from ferroviario import menù_categorie2
from aereo import menù_categorie3

def mostra_trasporto(trasporto):
    if trasporto == "Marittimo":
        emissioni = [5000, 5200, 5100]
        incidenti = [20, 22, 19]
    elif trasporto == "Ferroviario":
        emissioni = [2000, 2100, 2050]
        incidenti = [415, 764, 1116]
    elif trasporto == "Aereo":
        emissioni = [3000, 3200, 3100]
        incidenti = [10, 9, 11]
    else:
        print("Scelta non valida!\n")
        return
    

def menù_trasporti():
    while True:
        print("\n===== Menù Trasporti =====")
        print("1. Marittimo")
        print("2. Ferroviario")
        print("3. Aereo")
        print("0. Esci")
        
        scelta = input("Seleziona un trasporto: ")
        
        if scelta == "0":
            print("Uscita dal programma.")
            break
        elif scelta == "1":
            mostra_trasporto("Marittimo")
            menù_categorie()  # collegamento: apre subito il menù categorie
        elif scelta == "2":
            mostra_trasporto("Ferroviario")
            menù_categorie2()
        elif scelta == "3":
            mostra_trasporto("Aereo")
            menù_categorie3()
        else:
            print("Scelta non valida, riprova!")

if __name__ == "__main__":
    menù_trasporti()
