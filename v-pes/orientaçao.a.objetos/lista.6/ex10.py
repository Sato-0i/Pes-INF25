
import pickle


class Estudante:
    def __init__(self, matricula, nome, sobrenome, idade):
        self.matricula = matricula
        self.nome = nome
        self.sobrenome = sobrenome
        self.idade = idade

    def apresentar(self):
        print(f"Matrícula: {self.matricula}")
        print(f"Nome: {self.nome} {self.sobrenome}")
        print(f"Idade: {self.idade}")


class Professor:
    def __init__(self, matricula, nome, sobrenome, idade, especializacao):
        self.matricula = matricula
        self.nome = nome
        self.sobrenome = sobrenome
        self.idade = idade
        self.especializacao = especializacao

    def apresentar(self):
        print(f"Matrícula: {self.matricula}")
        print(f"Nome: {self.nome} {self.sobrenome}")
        print(f"Idade: {self.idade}")
        print(f"Especialização: {self.especializacao}")


estudantes = []
professores = []


def cadastrar_estudante():
    matricula = input("Matrícula: ")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    idade = int(input("Idade: "))

    estudantes.append(
        Estudante(matricula, nome, sobrenome, idade)
    )
    print("Estudante cadastrado com sucesso!")


def cadastrar_professor():
    matricula = input("Matrícula: ")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    idade = int(input("Idade: "))
    especializacao = input("Especialização: ")

    professores.append(
        Professor(matricula, nome, sobrenome, idade, especializacao)
    )
    print("Professor cadastrado com sucesso!")


def listar_estudantes():
    if not estudantes:
        print("Nenhum estudante cadastrado.")

    for estudante in estudantes:
        estudante.apresentar()
        print("--------------------")


def listar_professores():
    if not professores:
        print("Nenhum professor cadastrado.")

    for professor in professores:
        professor.apresentar()
        print("--------------------")


def alterar_estudante_matricula():
    matricula = input("Digite a matrícula do estudante: ")

    for estudante in estudantes:
        if estudante.matricula == matricula:
            estudante.nome = input("Novo nome: ")
            estudante.sobrenome = input("Novo sobrenome: ")
            estudante.idade = int(input("Nova idade: "))
            print("Estudante alterado com sucesso!")
            return

    print("Estudante não encontrado.")


def alterar_estudante_nome():
    nome = input("Digite o nome do estudante: ")

    encontrados = [
        e for e in estudantes if e.nome.lower() == nome.lower()
    ]

    if not encontrados:
        print("Estudante não encontrado.")
        return

    for estudante in encontrados:
        estudante.apresentar()
        print("--------------------")


def alterar_professor_matricula():
    matricula = input("Digite a matrícula do professor: ")

    for professor in professores:
        if professor.matricula == matricula:
            professor.nome = input("Novo nome: ")
            professor.sobrenome = input("Novo sobrenome: ")
            professor.idade = int(input("Nova idade: "))
            professor.especializacao = input("Nova especialização: ")
            print("Professor alterado com sucesso!")
            return

    print("Professor não encontrado.")


def alterar_professor_nome():
    nome = input("Digite o nome do professor: ")

    encontrados = [
        p for p in professores if p.nome.lower() == nome.lower()
    ]

    if not encontrados:
        print("Professor não encontrado.")
        return

    for professor in encontrados:
        professor.apresentar()
        print("--------------------")


def excluir_estudante():
    matricula = input("Digite a matrícula do estudante: ")

    for estudante in estudantes:
        if estudante.matricula == matricula:
            estudantes.remove(estudante)
            print("Estudante excluído com sucesso!")
            return

    print("Estudante não encontrado.")


def excluir_professor():
    matricula = input("Digite a matrícula do professor: ")

    for professor in professores:
        if professor.matricula == matricula:
            professores.remove(professor)
            print("Professor excluído com sucesso!")
            return

    print("Professor não encontrado.")


# SALVAR DADOS
def salvar_dados():
    dados = {
        "estudantes": estudantes,
        "professores": professores
    }

    with open("cadastro.pkl", "wb") as arquivo:
        pickle.dump(dados, arquivo)

    print("Dados salvos com sucesso!")


# CARREGAR DADOS
def carregar_dados():
    global estudantes, professores

    try:
        with open("cadastro.pkl", "rb") as arquivo:
            dados = pickle.load(arquivo)

        estudantes = dados["estudantes"]
        professores = dados["professores"]

        print("Dados carregados com sucesso!")
        print("Total de estudantes:", len(estudantes))
        print("Total de professores:", len(professores))

    except FileNotFoundError:
        print("Arquivo não encontrado. Salve os dados primeiro.")


# MENU PRINCIPAL
while True:
    print("\n===== Sistema de Cadastro =====")
    print("1 - Cadastrar estudante")
    print("2 - Cadastrar professor")
    print("3 - Listar estudantes")
    print("4 - Listar professores")
    print("5 - Alterar estudante pela matrícula")
    print("6 - Alterar estudante pelo nome")
    print("7 - Alterar professor pela matrícula")
    print("8 - Alterar professor pelo nome")
    print("9 - Excluir estudante pela matrícula")
    print("10 - Excluir professor pela matrícula")
    print("11 - Salvar dados no disco")
    print("12 - Carregar dados do disco")
    print("0 - Sair")

    opcao = input("Opção: ")

    if opcao == "1":
        cadastrar_estudante()
    elif opcao == "2":
        cadastrar_professor()
    elif opcao == "3":
        listar_estudantes()
    elif opcao == "4":
        listar_professores()
    elif opcao == "5":
        alterar_estudante_matricula()
    elif opcao == "6":
        alterar_estudante_nome()
    elif opcao == "7":
        alterar_professor_matricula()
    elif opcao == "8":
        alterar_professor_nome()
    elif opcao == "9":
        excluir_estudante()
    elif opcao == "10":
        excluir_professor()
    elif opcao == "11":
        salvar_dados()
    elif opcao == "12":
        carregar_dados()
    elif opcao == "0":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida!")