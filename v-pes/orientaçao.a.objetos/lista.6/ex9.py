import pickle


class Pessoa:

    def __init__(self, nome, idade, altura, peso):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.peso = peso

    def exibir(self):
        print(
            "Nome:", self.nome,
            "| Idade:", self.idade,
            "| Altura:", self.altura,
            "| Peso:", self.peso
        )

    def calcular_imc(self):
        return self.peso / (self.altura * self.altura)

    def exibir_imc(self):
        print("Nome:", self.nome, "| IMC:", self.calcular_imc())


pessoas = []


while True:

    print("\nCadastro de Pessoas")
    print("-------------------")
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Excluir")
    print("4 - Atualizar")
    print("5 - Salvar dados")
    print("6 - Carregar dados")
    print("0 - Sair")

    opcao = input("Opção: ")

    # CADASTRAR
    if opcao == "1":

        print("\n--- CADASTRAR PESSOA ---")

        nome = input("Nome: ")
        idade = int(input("Idade: "))
        altura = float(input("Altura: "))
        peso = float(input("Peso: "))

        pessoa = Pessoa(nome, idade, altura, peso)
        pessoas.append(pessoa)

        print("Pessoa cadastrada com sucesso!")

    # LISTAR
    elif opcao == "2":

        print("\n--- LISTA DE PESSOAS ---")

        if len(pessoas) == 0:
            print("Nenhuma pessoa cadastrada.")
        else:
            for pessoa in pessoas:
                pessoa.exibir()

    # EXCLUIR
    elif opcao == "3":

        print("\n--- EXCLUIR PESSOA ---")

        nome = input("Digite o nome da pessoa: ")
        encontrou = False

        for pessoa in pessoas:
            if pessoa.nome == nome:
                pessoas.remove(pessoa)
                print("Pessoa excluída com sucesso!")
                encontrou = True
                break

        if encontrou == False:
            print("Pessoa não encontrada.")

    # ATUALIZAR
    elif opcao == "4":

        print("\n--- ATUALIZAR PESSOA ---")

        nome = input("Digite o nome da pessoa: ")
        encontrou = False

        for pessoa in pessoas:
            if pessoa.nome == nome:

                print("Pessoa encontrada!")

                pessoa.idade = int(input("Nova idade: "))
                pessoa.altura = float(input("Nova altura: "))
                pessoa.peso = float(input("Novo peso: "))

                print("Pessoa atualizada com sucesso!")
                encontrou = True
                break

        if encontrou == False:
            print("Pessoa não encontrada.")

    # SALVAR DADOS
    elif opcao == "5":

        with open("pessoas.pkl", "wb") as arquivo:
            pickle.dump(pessoas, arquivo)

        print("Dados salvos com sucesso!")

    # CARREGAR DADOS
    elif opcao == "6":

        try:
            with open("pessoas.pkl", "rb") as arquivo:
                pessoas = pickle.load(arquivo)

            print("Dados carregados com sucesso!")

        except FileNotFoundError:
            print("Arquivo não encontrado. Salve os dados primeiro.")

    # SAIR
    elif opcao == "0":

        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")
        