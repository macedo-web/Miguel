class Produto:

    def __init__(self, nome: str, preco: float, estoque: int): 

        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def adicionar_estoque(self, quantidade: int) -> bool:
        if quantidade <= 0:
            print("Operração rejeitada")
            return False
        else:
            self.estoque += quantidade
            print(f"Fomram adicionados {quantidade} unidades do produto {self.nome}.")
            return True

    def remover_estoque(self, quantidade: int) -> bool:
        if quantidade <= 0 or quantidade > self.estoque:
            print("Operração rejeitada")
            return False
        else:
            self.estoque -= quantidade
            print(f"Formam removidas {quantidade} unidades do produto {self.nome}.")
            return True

    def calcular_valor_total_estoque(self) -> float:
        return self.preco * self.estoque

