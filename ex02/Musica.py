class Musica:
    def __init__(
        self,
        titulo: str = None,
        artista: str = None,
        duracaoSegundos: int = 0,
        tocando: bool = False,
        numeroReproducoes: int = 0
    ):
        self.titulo = titulo
        self.artista = artista
        self.duracaoSegundos = duracaoSegundos
        self.tocando = tocando
        self.numeroReproducoes = numeroReproducoes

    def tocar(self):
        self.tocando = True
        self.numeroReproducoes += 1

    def pausar(self):
        self.tocando = False

    def exibir_ficha(self):
        print(self.titulo)
        print(self.artista)
        print(self.duracaoSegundos)
        print(self.numeroReproducoes)


    

