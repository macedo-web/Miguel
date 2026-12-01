from Livro import Livro

def main():  
        livro1= Livro("Senhor dos Anéis", "Tolkien", 500, True)
        livro2 = Livro("O Jogo dos Tronos", "George", 450, True)

        livro1.alugar_livro()
        print(livro1.disponibilidade)
        print(livro2.disponibilidade)

if __name__ == "__main__":
    main()
