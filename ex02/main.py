from Musica import Musica

def main() -> None:
    musica1 = Musica()
    musica1.titulo = "Let It Be"
    musica1.artista = "The Beatles"
    musica1.duracaoSegundos = 230
    musica1.tocando = False
    musica1.numeroReproducoes = 0

    musica2 = Musica()
    musica2.titulo = "Pain It, Black"
    musica2.artista = "The Rolling Stones"
    musica2.duracaoSegundos = 202
    musica2.tocando = False
    musica2.numeroReproducoes = 0

    musica1.tocar()
    musica1.tocar()
    musica1.tocar()

    print(musica1.numeroReproducoes)
    print(musica2.numeroReproducoes)


if __name__ == "__main__":
    main()
