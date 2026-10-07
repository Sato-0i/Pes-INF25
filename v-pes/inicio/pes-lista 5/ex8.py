def converter(horario):
    hora = int(horario[0:2])
    minuto = horario[3:5]

    if hora >= 12:
        periodo = "P"

        if hora > 12:
            hora = hora - 12

    else:
        periodo = "A"

        if hora == 0:
            hora = 12

    hora_convertida = str(hora) + ":" + minuto

    return hora_convertida, periodo


def imprimir(horario):
    hora, periodo = converter(horario)

    if periodo == "A":
        print(hora, "A.M.")
    else:
        print(hora, "P.M.")


while True:

    horario = input("Digite o horário (HH:MM): ")

    imprimir(horario)

    continuar = input("Deseja converter outro horário? (S/N): ")

    if continuar.upper() != "S":
        print("Programa encerrado.")
        break
