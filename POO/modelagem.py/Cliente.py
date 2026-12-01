class Cliente:
    def __init__(
        self,
        nome: str = "Miguel",
        cpf: str = "01581110014",
        data_nascimento: str = "18/07/1994",
        estado_civil: str = "Solteiro",
        formacao: str = "Ensino Superior" 
    ):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.estado_civil = estado_civil
        self.formacao = formacao

    def adicionar_formacao(self, nova_formacao: str):
       
        if nova_formacao not in self.formacoes:
            self.formacoes.append(nova_formacao)
            print(f"Formação '{nova_formacao}' adicionada com sucesso para"f" {self.nome}.")
        else:
            print(f"Não foi possível adicionar '{nova_formacao}' (inválida ou já"" cadastrada).")

    def alterar_estado_civil(self, novo_estado: str) -> None:
        self.estado_civil = novo_estado
        print("Estado civil alterado!")


    def atualizar_nome (self, novo_nome: str) -> None:
        self.nome = novo_nome
        print("Nome atuallizado!")

    
