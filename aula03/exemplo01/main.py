from aula03.exemplo01.Produto import Produto

def main():
        produto1 = Produto("Teclado", 150.00, 10)
        produto2 = Produto("Mouse", 80.00, 10)
        produto3 = Produto("Monitor", 300.00, 5)
        produto4 = Produto("Notebook", 1500.00, 3)
        produto5 = Produto("Tablet", 800.00, 7)
        produto6 = Produto("Smartphone", 1200.00, 5)

    
        print("\n=== Estoque Eletrônicos ===")

        res1 =  produto1.adicionar_estoque(5)
     #Variavel para validar o valor boleano
        print( f"Sucesso: {res1} | {produto1.estoque}")

        produto2.remover_estoque(3)
        print(produto2.estoque)

        produto3.remover_estoque(20)
        print(produto3.estoque)

        produto4.adicionar_estoque(-5)
        print(produto4.estoque)

        produto5.remover_estoque(-3)
        print(produto5.estoque)

        produto6.remover_estoque(0)
        print(produto6.estoque)

if __name__ == "__main__":
    main()
