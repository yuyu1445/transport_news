#import requests

# URL per il dataset Eurostat 'rail_ac_catnmbr' in formato CSV (SDMX 3.0)
#url = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/3.0/data/dataflow/ESTAT/rail_ac_catnmbr/1.0?compress=true&format=csvdata&formatVersion=2.0&lang=en&labels=name"

# Invia richiesta HTTP GET
#response = requests.get(url)

# Verifica se la richiesta ha avuto successo
#if response.status_code == 200:
    # Salva il contenuto come file CSV
    #csv_file = "rail_ac_catnmbr.csv.gz"
   # with open(csv_file, "wb") as f:
        #f.write(response.content)
    #print(f"Dati scaricati con successo e salvati in '{csv_file}'")
#else:
    #print(f"Errore nel download: codice HTTP {response.status_code}")


import requests

# URL per il dataset Eurostat 'rail_ac_catnmbr' in formato CSV (SDMX 3.0)
url = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/3.0/data/dataflow/ESTAT/tran_sf_marves/1.0?compress=true&format=csvdata&formatVersion=2.0&lang=en&labels=name"

# Invia richiesta HTTP GET
response = requests.get(url)

# Verifica se la richiesta ha avuto successo
if response.status_code == 200:
    # Salva il contenuto come file CSV
    csv_file = "tran_sf_marves.csv"
    with open(csv_file, "wb") as f:
        f.write(response.content)
    print(f"Dati scaricati con successo e salvati in '{csv_file}'")
else:
    print(f"Errore nel download: codice HTTP {response.status_code}")
    
