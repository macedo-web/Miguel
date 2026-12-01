from Celular import Celular

def main():
        celular1 = Celular("Xiaomi", "POCO F5", 100)
        celular2 = Celular("Apple", "Iphone", 60)

        print("\n=== BATERIA DOS CELULARES ===\n")

        celular1.carregar_bateria(20)

        celular2.carregar_bateria(40)
        
        celular1.consumir_bateria(30)

        celular1.carregar_bateria(40) #por causa da função min() a saida fica 100 ao inves de 110

        celular2.carregar_bateria(-20)

        celular1.consultar_bateria()
        celular2.consultar_bateria()



if __name__ == "__main__":
    main()
