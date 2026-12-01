class Pet:
    def __init__(                 #construtor: função especial representante: init : obriga o objeto a nascer com esses atributos
        self,                     #self: obrigação do python apôs o construtor                   
        nome: str = None,         #caracteristicas: estados
        especie: str = None,      #construtor: define as caracteristicas obrigatórias do objeto
        idade: int = 0,           #self: armazena/recebe os valores
        peso: float = 0.0,
        vacinado: bool = False,
    ):
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.peso = peso
        self.vacinado = vacinado
