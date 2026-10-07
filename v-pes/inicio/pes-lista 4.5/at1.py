# SISTEMA DE CONTROLE DE ACESSO A LABORATÓRIOS
# ---------------------------------------------

professores = {
    "001": "Prof Thiago Paes",
    "002": "Prof Schalata",
    "003": "Prof Ignácio",
    "004": "Prof Ryan",
    "005": "Prof André",
    "006": "Profª Fabiana",
    "007": "Prof Alberto",
    "008": "Prof Juliano",
    "009": "Prof Thiago Waltrik",
    "010": "Prof João Eduardo"
}

laboratorios = [
    "Lab102",
    "Lab103",
    "Lab104",
    "Lab105",
    "Lab106",
    "Lab107"
]

acessos = {
    "Lab102": ["003", "001", "004", "005", "006"],
    "Lab103": ["007"],
    "Lab104": ["004", "008", "002", "005"],
    "Lab105": ["003", "007", "009", "001"],
    "Lab106": ["002", "003", "009", "001"],
    "Lab107": ["005", "002", "009", "001", "010"]
}


# FUNÇÕES DE PROFESSORES

def cadastrar_professor():
    print("\n--- CADASTRAR PROFESSOR ---")

    codigo = input("Digite o código do professor: ").strip()

    if codigo in professores:
        print("Erro: este código já está cadastrado.")
        return

    nome = input("Digite o nome do professor: ").strip()

    if nome == "":
        print("Erro: o nome não pode ficar vazio.")
        return

    professores[codigo] = nome

    print("Professor cadastrado com sucesso!")


def alterar_professor():
    print("\n--- ALTERAR PROFESSOR ---")

    codigo = input("Digite o código do professor: ").strip()

    if codigo not in professores:
        print("Professor não encontrado.")
        return

    print("Professor atual:", professores[codigo])

    nome = input("Digite o novo nome: ").strip()

    if nome == "":
        print("Erro: o nome não pode ficar vazio.")
        return

    professores[codigo] = nome

    print("Professor alterado com sucesso!")


def excluir_professor():
    print("\n--- EXCLUIR PROFESSOR ---")

    codigo = input("Digite o código do professor: ").strip()

    if codigo not in professores:
        print("Professor não encontrado.")
        return

    print("Professor:", professores[codigo])

    confirmar = input("Deseja realmente excluir? (S/N): ").upper()

    if confirmar == "S":
        for lab in laboratorios:
            if codigo in acessos[lab]:
                acessos[lab].remove(codigo)

        del professores[codigo]

        print("Professor excluído com sucesso!")
    else:
        print("Operação cancelada.")


def listar_professores():
    print("\n--- LISTA DE PROFESSORES ---")

    if len(professores) == 0:
        print("Nenhum professor cadastrado.")
        return

    for codigo in sorted(professores):
        print(f"{codigo} - {professores[codigo]}")



# FUNÇÕES DE ACESSOS


def cadastrar_acesso():
    print("\n--- CADASTRAR ACESSO ---")

    laboratorio = input("Digite o laboratório: ").strip()

    if laboratorio not in laboratorios:
        print("Laboratório inválido.")
        print("Laboratórios disponíveis:", ", ".join(laboratorios))
        return

    codigo = input("Digite o código do professor: ").strip()

    if codigo not in professores:
        print("Professor não encontrado.")
        return

    if codigo in acessos[laboratorio]:
        print("Este professor já possui acesso a este laboratório.")
        return

    acessos[laboratorio].append(codigo)

    print("Acesso cadastrado com sucesso!")


def alterar_acesso():
    print("\n--- ALTERAR ACESSO ---")

    laboratorio_atual = input("Digite o laboratório atual: ").strip()

    if laboratorio_atual not in laboratorios:
        print("Laboratório inválido.")
        return

    codigo_atual = input("Digite o código atual do professor: ").strip()

    if codigo_atual not in acessos[laboratorio_atual]:
        print("Este acesso não existe.")
        return

    novo_laboratorio = input("Digite o novo laboratório: ").strip()

    if novo_laboratorio not in laboratorios:
        print("Novo laboratório inválido.")
        return

    novo_codigo = input("Digite o novo código do professor: ").strip()

    if novo_codigo not in professores:
        print("Professor não encontrado.")
        return

    acessos[laboratorio_atual].remove(codigo_atual)

    if novo_codigo not in acessos[novo_laboratorio]:
        acessos[novo_laboratorio].append(novo_codigo)

    print("Acesso alterado com sucesso!")


def excluir_acesso():
    print("\n--- EXCLUIR ACESSO ---")

    laboratorio = input("Digite o laboratório: ").strip()

    if laboratorio not in laboratorios:
        print("Laboratório inválido.")
        return

    codigo = input("Digite o código do professor: ").strip()

    if codigo not in acessos[laboratorio]:
        print("Acesso não encontrado.")
        return

    nome = professores.get(codigo, "Professor não cadastrado")

    print(f"Acesso: {laboratorio} - {codigo} - {nome}")

    confirmar = input("Deseja realmente excluir? (S/N): ").upper()

    if confirmar == "S":
        acessos[laboratorio].remove(codigo)
        print("Acesso excluído com sucesso!")
    else:
        print("Operação cancelada.")


def listar_acessos():
    print("\n--- LISTA DE ACESSOS ---")

    for laboratorio in laboratorios:
        print(f"\n{laboratorio}:")

        if len(acessos[laboratorio]) == 0:
            print("  Nenhum professor autorizado.")
        else:
            for codigo in acessos[laboratorio]:
                nome = professores.get(codigo, "Professor não encontrado")
                print(f"  {codigo} - {nome}")


# TESTE DE ACESSO

def testar_acesso():
    print("\n--- TESTE DE ACESSO ---")

    laboratorio = input("Digite o laboratório: ").strip()
    codigo = input("Digite o código do professor: ").strip()

    if laboratorio not in laboratorios:
        print("Laboratório inválido.")
        return

    if codigo not in professores:
        print("Professor não cadastrado.")
        return

    nome = professores[codigo]

    print("\n--------------------------------")
    print("RESULTADO DO TESTE")
    print("--------------------------------")
    print(f"Professor: {nome}")
    print(f"Código:    {codigo}")
    print(f"Laboratório: {laboratorio}")

    if codigo in acessos[laboratorio]:
        print("STATUS: ACESSO PERMITIDO")
    else:
        print("STATUS: ACESSO NEGADO")

    print("--------------------------------")


# MENUS
# ---------------------------------------------

def menu_professores():
    while True:
        print("\n================================")
        print("       CADASTRO DE PROFESSORES")
        print("================================")
        print("1 - Adicionar professor")
        print("2 - Alterar professor")
        print("3 - Excluir professor")
        print("4 - Listar professores")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_professor()

        elif opcao == "2":
            alterar_professor()

        elif opcao == "3":
            excluir_professor()

        elif opcao == "4":
            listar_professores()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def menu_acessos():
    while True:
        print("\n================================")
        print("          CADASTRO DE ACESSOS")
        print("================================")
        print("1 - Adicionar acesso")
        print("2 - Alterar acesso")
        print("3 - Excluir acesso")
        print("4 - Listar acessos")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_acesso()

        elif opcao == "2":
            alterar_acesso()

        elif opcao == "3":
            excluir_acesso()

        elif opcao == "4":
            listar_acessos()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


# MENU PRINCIPAL
# ---------------------------------------------

def menu_principal():
    while True:
        print("\n")
        print("============================================")
        print("   SISTEMA DE CONTROLE DE ACESSO - LABS")
        print("============================================")
        print("1 - Cadastro de professores")
        print("2 - Cadastro de acessos")
        print("3 - Testar acesso ao laboratório")
        print("4 - Listar professores")
        print("5 - Listar acessos")
        print("0 - Sair")
        print("============================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_professores()

        elif opcao == "2":
            menu_acessos()

        elif opcao == "3":
            testar_acesso()

        elif opcao == "4":
            listar_professores()

        elif opcao == "5":
            listar_acessos()

        elif opcao == "0":
            print("\nSistema encerrado.")
            break

        else:
            print("Opção inválida!")


# INÍCIO DO PROGRAMA
# ---------------------------------------------

menu_principal()
