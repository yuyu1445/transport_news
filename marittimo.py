# categorie.py
import tkinter as tk
from Incidenti_marittimi import mostra_incidenti# 🔗 import della funzione dal secondo file
from suicidi import mostra_suicidi
from inquinamento_marittimo import mostra_inquinamento

descrizioni = {
    "Incidenti": "Informazioni sugli incidenti: statistiche, prevenzione e rischi.",
    "Suicidi": "Informazioni sui suicidi: dati, prevenzione e supporto.",
    "Inquinamento": "Informazioni sull'inquinamento: impatto ambientale e misure di riduzione.",
    "Consumo": "Informazioni sul consumo: risorse, abitudini e sostenibilità.",
    "Tecnologie": "Informazioni sulle tecnologie: innovazione, diffusione e impatti sociali.",
    "Trasporto": "Informazioni sul trasporto: modalità, sicurezza e impatto ambientale."
}

def mostra_pagina(categoria):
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

    testo = descrizioni[categoria]
    pagina = tk.Tk()
    pagina.title(f"Categoria: {categoria}")

    label = tk.Label(
        pagina, 
        text=f"📌 {categoria}\n\n{testo}", 
        font=("Arial", 12), 
        justify="left", 
        padx=20, pady=20
    )
    label.pack()

    button = tk.Button(pagina, text="Chiudi", command=pagina.destroy)
    button.pack(pady=10)

    pagina.mainloop()

def menù_categorie():
    categorie = list(descrizioni.keys())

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
            mostra_pagina(categoria)
        elif scelta in map(str, range(2, len(categorie)+2)):
            categoria = categorie[int(scelta)-2]
            mostra_pagina(categoria)
        elif scelta in map(str, range(3, len(categorie)+3)):
            categoria = categorie[int(scelta)-3]
            mostra_pagina(categoria)
        else:
            print("Scelta non valida, riprova!")

if __name__ == "__main__":
    menù_categorie()
