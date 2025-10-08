
class Incidenti_aerei:
    def __init__(self, numero, paesi, anni):
        super().__init__(numero, paesi,anni)
        self.anni = anni
        self.incidenti = self.incidenti()
        self.paesi = self.paesi()

class Consumo_aereo:
    def __init__(self, consumo, paesi, anni):
        super().__init__(consumo,paesi,anni)
        self.consumo = consumo
        self.paesi = paesi
        self.anni = anni

class Inquinamento_aereo:
    def __init__(self, inquinamento, paesi, anni):
        super().__init__(inquinamento,paesi,anni)
        self.inquinamento = inquinamento
        self.paesi = paesi
        self.anni = anni