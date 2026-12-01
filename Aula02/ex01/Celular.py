class Celular:
    def __init__(self, marca: str = None, modelo: str = None, armazenamento: int = 0, bateria: int = 0, ligado = False):
        self.marca = marca
        self.modelo = modelo
        self.armazenamento = armazenamento
        self.bateria = bateria
        self.ligado = ligado

    def main():
        celular1 = Celular("Xiaomi", "Poco F5", 120, 71, True)

        