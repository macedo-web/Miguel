class Pedido:
    def __init__(
        self,
        numeroPedido: str = None,
        nomeCliente: str = None,
        item: str = None,
        valorTotal: float = 0,
        status: str = None
    ):
        self.numeroPedido = numeroPedido
        self.nomeCliente = nomeCliente
        self.item = item
        self.valorTotal = valorTotal
        self.status = status

    def atualizar_status(self, novo_status = str):
        self.status = novo_status

    def adicionar_taxaEntrega(self, taxa = float):
        self.valorTotal += taxa 

    def cancelar(self):
        self.status = "CANCELADO"
        self.valorTotal = 0
    