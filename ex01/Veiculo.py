class Veiculo:
    def __init__(self, marca: str = None, modelo: str = None, ano: str = None, preco: float = 0.0, ligado: bool = False):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.preco = preco
        self.ligado = ligado

    def ligar(self):
         self.ligado = True
         print(f"O {self.modelo} ligou o motor.")

     #  def ligar(self, estado: bool = True):
     #         self.ligado = estado #possivel alternativa

    def desligar(self):
         self.ligado = False
         print(f"O {self.modelo} foi desligado.")

    def aplicar_desconto(self, desconto: float):
         self.preco = self.preco - desconto
         
         




    
    