from dataclasses import dataclass

@dataclass # Cria o __init__ automaticamente a partir dos atributos declarados no topo da classe.
class Produto:
    nome: str
    preco: float
    estoque: int

    def remover_estoque(self, quantidade: int) -> bool:
        if not (0 <= quantidade <= self.estoque):
            print("Operação rejeitada")
            return False

        self.estoque -= quantidade
        print(f"Formam removidas {quantidade} unidades do produto {self.nome}.")
        return True