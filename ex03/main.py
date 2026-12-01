from Pedido import Pedido

def main():
    pedido1 = Pedido()
    pedido1.numeroPedido = "Mesa 1"
    pedido1.nomeCliente = "Gustavo"
    pedido1.item = "X-Burguer"
    pedido1.valorTotal = 21.90
    pedido1.status = "Pedido Realizado"

    pedido2 = Pedido()
    pedido2.numeroPedido = "Tele-Entrega"
    pedido2.nomeCliente = "Pedro"
    pedido2.item = "Pizza"
    pedido2.valorTotal = 69.90
    pedido2.status = "Pedido em Andamento"

    pedido2.atualizar_status("Pronto para Envio")

    pedido2.adicionar_taxaEntrega(8.00)

    pedido1.cancelar()

    print(pedido1.valorTotal, pedido1.status)
    print(pedido2.valorTotal, pedido2.status)


if __name__ == "__main__":
    main()
