from Cliente import Cliente

def main() -> None:
    cliente1 = Cliente()
    cliente1.nome = "Miguel"
    cliente1.cpf = "015.811.100.14"
    cliente1.data_nascimento = "18/07/1994"
    cliente1.estado_civil = "Solteiro"
    cliente1.formacao = "Ensino Superior Completo"

    cliente2 = Cliente()
    cliente2.nome = "Fernando"
    cliente2.cpf = "017.845.550.08"
    cliente2.data_nascimento = "12/05/1992"
    cliente2.estado_civil = "Casado"
    cliente2.formacao = "Ensino Superior Incompleto"

    print(cliente1.nome, cliente1.cpf, cliente1.data_nascimento, cliente1.estado_civil, cliente1.formacao)
    print(cliente2.nome, cliente2.cpf, cliente2.data_nascimento, cliente2.estado_civil, cliente2.formacao)

    cliente1.alterar_estado_civil("Casado")
    print(cliente1.estado_civil)

    cliente2.atualizar_nome("Fernando Torres")
    print(cliente2.nome)

    print(cliente1.nome, cliente1.cpf, cliente1.data_nascimento, cliente1.estado_civil, cliente1.formacao)
    print(cliente2.nome, cliente2.cpf, cliente2.data_nascimento, cliente2.estado_civil, cliente2.formacao)


if __name__ == "__main__":
    main()