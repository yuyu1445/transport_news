# categorie.py
import tkinter as tk
from incidenti_aerei import mostra_incidenti 
from suicidi import mostra_suicidi
from inquinamento_aereo import mostra_inquinamento
from consumo_aereo import mostra_consumo
from tecnologie import mostra_tecnologie
from trasporto_aereo import mostra_modelli_aerei

def mostra_info_categoria(categoria):
    descrizioni = {
        "Incidenti": "Informazioni sugli incidenti: statistiche, prevenzione e rischi.",
        "Suicidi": "Informazioni sui suicidi: dati, prevenzione e supporto.",
        "Inquinamento": "Informazioni sull'inquinamento: impatto ambientale e misure di riduzione.",
        "Consumo": "Informazioni sul consumo: risorse, abitudini e sostenibilità.",
        "Tecnologie": "Informazioni sulle tecnologie: innovazione, diffusione e impatti sociali.",
        "Modelli di Trasporto": "Informazioni sul trasporto: modalità, sicurezza e impatto ambientale."
    }
    
    if categoria == "Incidenti":
        # se scelgo Incidenti → lancio il grafico
        mostra_incidenti()
        return
    if categoria == "Suicidi":
        # se scelgo Incidenti → lancio il grafico
        mostra_suicidi()
        return
    if categoria == "Inquinamento":
        # se scelgo Incidenti → lancio il grafico
        mostra_inquinamento()
        return
    if categoria == "Consumo":
        # se scelgo Incidenti → lancio il grafico
        mostra_consumo()
        return
    if categoria == "Tecnologie":
        # se scelgo Incidenti → lancio il grafico
        mostra_tecnologie()
        return
    if categoria == "Modelli di Trasporto":
        # se scelgo Incidenti → lancio il grafico
        mostra_modelli_aerei()
        return
    else:
        print("Scelta non valida!\n")


def menù_categorie3():
    categorie = ["Incidenti", "Suicidi", "Inquinamento", "Consumo", "Tecnologie", "Modelli di Trasporto"]
    
    while True:
        print("\n===== Menù Categorie =====")
        for i, cat in enumerate(categorie, start=1):
            print(f"{i}. {cat}")
        print("0. Esci")
        
        scelta = input("Seleziona una categoria (0-6): ")
        
        if scelta == "0":
            print("Uscita dal menù categorie.")
            break
        elif scelta in map(str, range(1, len(categorie)+1)):
            categoria = categorie[int(scelta)-1]
            mostra_info_categoria(categoria)
        elif scelta in map(str, range(2, len(categorie)+2)):
            categoria = categorie[int(scelta)-2]
            mostra_info_categoria(categoria)
        elif scelta in map(str, range(3, len(categorie)+3)):
            categoria = categorie[int(scelta)-3]
            mostra_info_categoria(categoria)
        elif scelta in map(str, range(4, len(categorie)+4)):
            categoria = categorie[int(scelta)-4]
            mostra_info_categoria(categoria)
        elif scelta in map(str, range(5, len(categorie)+5)):
            categoria = categorie[int(scelta)-5]
            mostra_info_categoria(categoria)
        elif scelta in map(str, range(6, len(categorie)+6)):
            categoria = categorie[int(scelta)-6]
            mostra_info_categoria(categoria)
        else:
            print("Scelta non valida, riprova!")


# Questo permette di eseguire solo il menù categorie
if __name__ == "__main__":
    menù_categorie3()
