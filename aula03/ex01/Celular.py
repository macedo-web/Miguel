from dataclasses import dataclass

@dataclass # Cria o __init__ automaticamente a partir dos atributos declarados no topo da classe.

class Celular:
    marca : str
    modelo : str
    bateria : int

    def carregar_bateria(self, quantidade: int) -> bool:
        if quantidade <= 0 or self.bateria == 100:
            print("Não foi possivel carregar o celular")
            return False
        
        self.bateria = min(100, self.bateria + quantidade) #função min escolhe o menor valor dentro dos parametros
        print(f'Foi carregado {quantidade} % da bateria do {self.modelo}')
        return True

    def consumir_bateria(self, quantidade: int) -> bool:
        self.bateria -= quantidade
        print(f'Foi consumida {quantidade} % da bateria do {self.modelo}')
        return True

    def consultar_bateria(self) -> bool:
        print(f"\nA bateria atual do {self.modelo} está em {self.bateria}%")

    

    