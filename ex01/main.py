from Veiculo import Veiculo

def main() -> None:
    veiculo1 = Veiculo()
    veiculo1.marca = "Renault"
    veiculo1.modelo = "Boreal"
    veiculo1.ano = "2024"
    veiculo1.preco = 182990.00
    veiculo1.ligado = False

# ou veiculo1 = Veiculo("Renault", "Boreal", "2024", 182990.00, False) Instanciação com argumentos

    veiculo2 = Veiculo()
    veiculo2.marca = "Volkswagen"
    veiculo2.modelo = "Fusca"
    veiculo2.ano = "1996"
    veiculo2.preco = 51684.00
    veiculo2.ligado = False

    veiculo1.ligar()
    print(veiculo1.ligado)

    veiculo2.aplicar_desconto(3000.00)
    print(veiculo2.preco)


    print(veiculo1.ligado, veiculo1.preco)
    print(veiculo2.ligado, veiculo2.preco)

if __name__ == "__main__":
    main()
