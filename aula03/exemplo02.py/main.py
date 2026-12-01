from Produto import Produto

def main():
        produto1 = Produto("Teclado", 150.00, 10)
        produto2 = Produto("Mouse", 80.00, 10)

        print(f"\n==== ESTOQUE INFORMÁTICA ====\n")

        sucesso = produto1.remover_estoque(3)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto1.estoque}\n")

        sucesso = produto1.remover_estoque(15)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto1.estoque}\n")

        sucesso = produto1.remover_estoque(-2)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto1.estoque}\n")

        sucesso = produto1.remover_estoque(0)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto1.estoque}\n")

        sucesso = produto1.remover_estoque(10)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto1.estoque}\n")

        sucesso = produto1.remover_estoque(5)
        print(f"Operaração válida? {sucesso} | Estoque Atual: {produto2.estoque}\n")

if __name__ == "__main__":
    main()
