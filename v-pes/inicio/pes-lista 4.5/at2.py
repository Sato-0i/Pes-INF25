from datetime import datetime



# DADOS PRÉ-CADASTRADOS
# ---------------------------------------------


condutores = {
    "001": "Roberto Souza",
    "002": "João Graciano",
    "003": "Karine Silva",
    "004": "Pedro Luiz",
    "005": "Maria Catarina",
    "006": "Júlio Cardoso",
    "007": "Altivo Antônio",
    "008": "Jorge Gonçalves",
    "009": "Marcos Vinícius",
    "010": "Heleno Nunes",
    "011": "Mara Cristina",
    "012": "Otávio Rocha"
}

caminhoes = {
    "001": "Monobloco",
    "002": "Scania 112 HW",
    "003": "Volkswagen Express 4150",
    "004": "Volkswagen Express 6160",
    "005": "Volkswagen VW 17230 Worker",
    "006": "Volkswagen Express 9170",
    "007": "Iveco Daily 40s14",
    "008": "Iveco Tectro 310E28"
}


saidas = []



# CADASTRO DE CAMINHÕES
# ---------------------------------------------


def cadastrar_caminhao():
    print("\n--- CADASTRAR CAMINHÃO ---")

    codigo = input("Código do caminhão: ")

    if codigo in caminhoes:
        print("Este caminhão já está cadastrado.")
        return

    nome = input("Descrição/modelo do caminhão: ")

    if nome == "":
        print("A descrição não pode ficar vazia.")
        return

    caminhoes[codigo] = nome

    print("Caminhão cadastrado com sucesso!")


def alterar_caminhao():
    print("\n--- ALTERAR CAMINHÃO ---")

    codigo = input("Código do caminhão: ")

    if codigo not in caminhoes:
        print("Caminhão não encontrado.")
        return

    print("Modelo atual:", caminhoes[codigo])

    novo_nome = input("Nova descrição/modelo: ")

    if novo_nome == "":
        print("A descrição não pode ficar vazia.")
        return

    caminhoes[codigo] = novo_nome

    print("Caminhão alterado com sucesso!")


def excluir_caminhao():
    print("\n--- EXCLUIR CAMINHÃO ---")

    codigo = input("Código do caminhão: ")

    if codigo not in caminhoes:
        print("Caminhão não encontrado.")
        return

    print("Caminhão:", caminhoes[codigo])

    confirmar = input("Deseja realmente excluir? (S/N): ")

    if confirmar.upper() == "S":
        del caminhoes[codigo]
        print("Caminhão excluído com sucesso!")
    else:
        print("Operação cancelada.")


def listar_caminhoes():
    print("\n--- LISTA DE CAMINHÕES ---")

    if len(caminhoes) == 0:
        print("Nenhum caminhão cadastrado.")
        return

    for codigo in sorted(caminhoes):
        print(codigo, "-", caminhoes[codigo])


# CADASTRO DE CONDUTORES
# ---------------------------------------------


def cadastrar_condutor():
    print("\n--- CADASTRAR CONDUTOR ---")

    codigo = input("Código do condutor: ")

    if codigo in condutores:
        print("Este condutor já está cadastrado.")
        return

    nome = input("Nome do condutor: ")

    if nome == "":
        print("O nome não pode ficar vazio.")
        return

    condutores[codigo] = nome

    print("Condutor cadastrado com sucesso!")


def alterar_condutor():
    print("\n--- ALTERAR CONDUTOR ---")

    codigo = input("Código do condutor: ")

    if codigo not in condutores:
        print("Condutor não encontrado.")
        return

    print("Nome atual:", condutores[codigo])

    novo_nome = input("Novo nome: ")

    if novo_nome == "":
        print("O nome não pode ficar vazio.")
        return

    condutores[codigo] = novo_nome

    print("Condutor alterado com sucesso!")


def excluir_condutor():
    print("\n--- EXCLUIR CONDUTOR ---")

    codigo = input("Código do condutor: ")

    if codigo not in condutores:
        print("Condutor não encontrado.")
        return

    print("Condutor:", condutores[codigo])

    confirmar = input("Deseja realmente excluir? (S/N): ")

    if confirmar.upper() == "S":
        del condutores[codigo]
        print("Condutor excluído com sucesso!")
    else:
        print("Operação cancelada.")


def listar_condutores():
    print("\n--- LISTA DE CONDUTORES ---")

    if len(condutores) == 0:
        print("Nenhum condutor cadastrado.")
        return

    for codigo in sorted(condutores):
        print(codigo, "-", condutores[codigo])



# REGISTRAR SAÍDA
# ---------------------------------------------


def registrar_saida():
    print("\n--- REGISTRAR SAÍDA ---")

    codigo_caminhao = input("Código do caminhão: ")

    if codigo_caminhao not in caminhoes:
        print("Caminhão não cadastrado.")
        return

    codigo_condutor = input("Código do condutor: ")

    if codigo_condutor not in condutores:
        print("Condutor não cadastrado.")
        return

    for registro in saidas:

        if registro["caminhao"] == codigo_caminhao and registro["retorno"] is None:
            print("Este caminhão já está em rota.")
            return

    data_hora_saida = datetime.now()

    registro = {
        "caminhao": codigo_caminhao,
        "nome_caminhao": caminhoes[codigo_caminhao],
        "condutor": codigo_condutor,
        "nome_condutor": condutores[codigo_condutor],
        "saida": data_hora_saida,
        "retorno": None
    }

    saidas.append(registro)

    print("\nSaída registrada com sucesso!")
    print("Caminhão:", caminhoes[codigo_caminhao])
    print("Condutor:", condutores[codigo_condutor])
    print("Data e hora:",
          data_hora_saida.strftime("%d/%m/%Y %H:%M:%S"))


# REGISTRAR RETORNO
# ---------------------------------------------

def registrar_retorno():
    print("\n--- REGISTRAR RETORNO ---")

    codigo_caminhao = input("Código do caminhão: ")

    if codigo_caminhao not in caminhoes:
        print("Caminhão não cadastrado.")
        return

    codigo_condutor = input("Código do condutor: ")

    if codigo_condutor not in condutores:
        print("Condutor não cadastrado.")
        return

    registro_encontrado = None

    for registro in saidas:

        if (registro["caminhao"] == codigo_caminhao and
                registro["condutor"] == codigo_condutor and
                registro["retorno"] is None):

            registro_encontrado = registro
            break

    if registro_encontrado is None:
        print("Não foi encontrada uma saída correspondente.")
        return

    registro_encontrado["retorno"] = datetime.now()

    print("\nRetorno registrado com sucesso!")
    print("Caminhão:", registro_encontrado["nome_caminhao"])
    print("Condutor:", registro_encontrado["nome_condutor"])
    print("Data e hora de chegada:",
          registro_encontrado["retorno"].strftime("%d/%m/%Y %H:%M:%S"))


# CONSULTAR CAMINHÃO
# ---------------------------------------------

def consultar_caminhao():
    print("\n--- CONSULTAR CAMINHÃO ---")

    codigo = input("Código do caminhão: ")

    if codigo not in caminhoes:
        print("Caminhão não cadastrado.")
        return

    registro_encontrado = None

    for registro in reversed(saidas):

        if registro["caminhao"] == codigo:
            registro_encontrado = registro
            break

    print("\n------------------------------")
    print("CONSULTA DO CAMINHÃO")
    print("------------------------------")
    print("Código:", codigo)
    print("Caminhão:", caminhoes[codigo])

    if registro_encontrado is None:

        print("Situação: NUNCA SAIU")

    else:

        print("Condutor:", registro_encontrado["nome_condutor"])

        print("Saída:",
              registro_encontrado["saida"].strftime(
                  "%d/%m/%Y %H:%M:%S"
              ))

        if registro_encontrado["retorno"] is None:

            print("Situação: EM ROTA")
            print("O caminhão ainda não retornou.")

        else:

            print("Retorno:",
                  registro_encontrado["retorno"].strftime(
                      "%d/%m/%Y %H:%M:%S"
                  ))

            print("Situação: RETORNOU")

    print("------------------------------")


# LISTAR RETORNOS POR DATA
# ---------------------------------------------

def listar_retorno_por_data():
    print("\n--- CAMINHÕES QUE RETORNARAM ---")

    data = input("Digite a data (DD/MM/AAAA): ")

    try:
        data_consulta = datetime.strptime(
            data, "%d/%m/%Y"
        ).date()

    except ValueError:
        print("Data inválida.")
        return

    encontrou = False

    print("\n------------------------------")
    print("RETORNOS DO DIA:", data)
    print("------------------------------")

    for registro in saidas:

        if registro["retorno"] is not None:

            data_retorno = registro["retorno"].date()

            if data_retorno == data_consulta:

                encontrou = True

                print(
                    "Caminhão:",
                    registro["caminhao"],
                    "-",
                    registro["nome_caminhao"]
                )

                print(
                    "Condutor:",
                    registro["condutor"],
                    "-",
                    registro["nome_condutor"]
                )

                print(
                    "Retorno:",
                    registro["retorno"].strftime(
                        "%d/%m/%Y %H:%M:%S"
                    )
                )

                print("------------------------------")

    if not encontrou:
        print("Nenhum caminhão retornou nesta data.")


# LISTAR SAÍDAS POR DATA
# ---------------------------------------------

def listar_saidas_por_data():
    print("\n--- SAÍDAS DO DIA ---")

    data = input("Digite a data (DD/MM/AAAA): ")

    try:
        data_consulta = datetime.strptime(
            data, "%d/%m/%Y"
        ).date()

    except ValueError:
        print("Data inválida.")
        return

    encontrou = False

    print("\n------------------------------")
    print("SAÍDAS DO DIA:", data)
    print("------------------------------")

    for registro in saidas:

        if registro["saida"].date() == data_consulta:

            encontrou = True

            print(
                "Caminhão:",
                registro["caminhao"],
                "-",
                registro["nome_caminhao"]
            )

            print(
                "Condutor:",
                registro["condutor"],
                "-",
                registro["nome_condutor"]
            )

            print(
                "Saída:",
                registro["saida"].strftime(
                    "%d/%m/%Y %H:%M:%S"
                )
            )

            if registro["retorno"] is not None:

                print(
                    "Retorno:",
                    registro["retorno"].strftime(
                        "%d/%m/%Y %H:%M:%S"
                    )
                )

                print("Situação: RETORNOU")

            else:

                print("Situação: EM ROTA")

            print("------------------------------")

    if not encontrou:
        print("Nenhuma saída registrada nesta data.")


# VERIFICAR TODAS AS ENTREGAS DO DIA
# ---------------------------------------------

def verificar_entregas_do_dia():
    print("\n--- VERIFICAR ENTREGAS DO DIA ---")

    data = input("Digite a data (DD/MM/AAAA): ")

    try:
        data_consulta = datetime.strptime(
            data, "%d/%m/%Y"
        ).date()

    except ValueError:
        print("Data inválida.")
        return

    total = 0
    retornados = 0
    pendentes = 0

    for registro in saidas:

        if registro["saida"].date() == data_consulta:

            total += 1

            if registro["retorno"] is not None:
                retornados += 1

            else:
                pendentes += 1

    print("\n================================")
    print("SITUAÇÃO DAS ENTREGAS")
    print("================================")
    print("Data:", data)
    print("Total de saídas:", total)
    print("Caminhões que retornaram:", retornados)
    print("Caminhões pendentes:", pendentes)

    if total == 0:

        print("\nNenhuma saída registrada nesta data.")

    elif pendentes == 0:

        print("\nTODAS AS ENTREGAS DO DIA FORAM REALIZADAS!")

    else:

        print("\nAINDA EXISTEM ENTREGAS PENDENTES.")

        print("\nCaminhões que ainda não retornaram:")

        for registro in saidas:

            if (registro["saida"].date() == data_consulta and
                    registro["retorno"] is None):

                print(
                    registro["caminhao"],
                    "-",
                    registro["nome_caminhao"],
                    "-",
                    registro["nome_condutor"]
                )


# MENU DE CAMINHÕES
# ---------------------------------------------

def menu_caminhoes():

    while True:

        print("\n================================")
        print("       CADASTRO DE CAMINHÕES")
        print("================================")
        print("1 - Adicionar caminhão")
        print("2 - Alterar caminhão")
        print("3 - Excluir caminhão")
        print("4 - Listar caminhões")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_caminhao()

        elif opcao == "2":
            alterar_caminhao()

        elif opcao == "3":
            excluir_caminhao()

        elif opcao == "4":
            listar_caminhoes()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


# MENU DE CONDUTORES
# ---------------------------------------------

def menu_condutores():

    while True:

        print("\n================================")
        print("       CADASTRO DE CONDUTORES")
        print("================================")
        print("1 - Adicionar condutor")
        print("2 - Alterar condutor")
        print("3 - Excluir condutor")
        print("4 - Listar condutores")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_condutor()

        elif opcao == "2":
            alterar_condutor()

        elif opcao == "3":
            excluir_condutor()

        elif opcao == "4":
            listar_condutores()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


# MENU PRINCIPAL
# ---------------------------------------------

def menu_principal():

    while True:

        print("\n")
        print("============================================")
        print("          ALPHA ENTREGAS")
        print("       CONTROLE DE LOGÍSTICA")
        print("============================================")
        print("1 - Cadastro de caminhões")
        print("2 - Cadastro de condutores")
        print("3 - Registrar saída")
        print("4 - Registrar retorno")
        print("5 - Consultar caminhão")
        print("6 - Listar retornos por data")
        print("7 - Listar saídas por data")
        print("8 - Verificar entregas do dia")
        print("0 - Sair")
        print("============================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_caminhoes()

        elif opcao == "2":
            menu_condutores()

        elif opcao == "3":
            registrar_saida()

        elif opcao == "4":
            registrar_retorno()

        elif opcao == "5":
            consultar_caminhao()

        elif opcao == "6":
            listar_retorno_por_data()

        elif opcao == "7":
            listar_saidas_por_data()

        elif opcao == "8":
            verificar_entregas_do_dia()

        elif opcao == "0":
            print("\nSistema encerrado.")
            break

        else:
            print("Opção inválida!")



# INÍCIO
# ---------------------------------------------

menu_principal()
