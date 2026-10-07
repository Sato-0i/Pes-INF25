def moldura(linhas=1, colunas=1):

    if linhas < 1:
        linhas = 1
    elif linhas > 20:
        linhas = 20

    if colunas < 1:
        colunas = 1
    elif colunas > 20:
        colunas = 20

    print("+" + "-" * (colunas - 2) + "+") 

    for i in range(linhas - 2):
        print("|" + " " * (colunas - 2) + "|")

    if linhas > 1:
        print("+" + "-" * (colunas - 2) + "+")



linhas = int(input("Digite o número de linhas: "))
colunas = int(input("Digite o número de colunas: "))

moldura(linhas, colunas)
