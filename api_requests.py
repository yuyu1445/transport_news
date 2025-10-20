import requests

url = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/3.0/data/dataflow/ESTAT/rail_ac_catnmbr/1.0?compress=false&format=json&lang=en"
response = requests.get(url)


print(response.status_code)  # 200 → OK
print(response.text)         # testo della risposta
print(response.json())       # se il contenuto è JSON
