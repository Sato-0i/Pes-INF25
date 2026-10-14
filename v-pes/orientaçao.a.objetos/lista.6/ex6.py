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
    print("0 - Sair")

    opcao = input("Opção: ")

    if opcao == "1":

        print("\n--- CADASTRAR PESSOA ---")

        nome = input("Nome: ")
        idade = int(input("Idade: "))
        altura = float(input("Altura: "))
        peso = float(input("Peso: "))

        pessoa = Pessoa(nome, idade, altura, peso)

        pessoas.append(pessoa)

        print("Pessoa cadastrada com sucesso!")

    elif opcao == "2":

        print("\n--- LISTA DE PESSOAS ---")

        if len(pessoas) == 0:
            print("Nenhuma pessoa cadastrada.")

        else:

            for pessoa in pessoas:
                pessoa.exibir()

    elif opcao == "0":

        print("Programa encerrado.")
        break

    else:

        print("Opção inválida!")
