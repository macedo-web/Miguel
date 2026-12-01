class Livro:
    def __init__(self, titulo: str = None, autor: str = None, quantidade: int = 0, disponibilidade: bool = True):
        self.titulo = titulo
        self.autor = autor
        self.quantidade = quantidade
        self.disponibilidade = disponibilidade

    def alugar_livro(self):
        self.disponibilidade = False
        print(f"O {self.titulo} foi alugado.")

 