def numero_por_extenso(numero):
    
    unidades = [
        "", "um", "dois", "três", "quatro",
        "cinco", "seis", "sete", "oito", "nove"
    ]

    especiais = {
        10: "dez",
        11: "onze",
        12: "doze",
        13: "treze",
        14: "quatorze",
        15: "quinze",
        16: "dezesseis",
        17: "dezessete",
        18: "dezoito",
        19: "dezenove"
    }

    dezenas = [
        "", "", "vinte", "trinta", "quarenta",
        "cinquenta", "sessenta", "setenta",
        "oitenta", "noventa"
    ]

    if numero < 10:
        return unidades[numero]

    if numero < 20:
        return especiais[numero]

    dezena = numero // 10
    unidade = numero % 10

    if unidade == 0:
        return dezenas[dezena]

    return dezenas[dezena] + " e " + unidades[unidade]


def ano_por_extenso(ano):

    if ano == 2000:
        return "dois mil"

    if ano < 2100:
        resto = ano - 2000

        if resto == 0:
            return "dois mil"

        return "dois mil e " + numero_por_extenso(resto)


def data_por_extenso(data):

    # Separando dia, mês e ano
    dia = int(data[0:2])
    mes = int(data[3:5])
    ano = int(data[6:10])

    meses = [
        "",
        "janeiro",
        "fevereiro",
        "março",
        "abril",
        "maio",
        "junho",
        "julho",
        "agosto",
        "setembro",
        "outubro",
        "novembro",
        "dezembro"
    ]

    # Verifica se o ano está dentro do intervalo
    if ano < 2000 or ano > 2100:
        return "Ano inválido!"

    # Verifica se o mês é válido
    if mes < 1 or mes > 12:
        return "Mês inválido!"

    # Verifica se o dia é válido
    if dia < 1 or dia > 31:
        return "Dia inválido!"

    dia_extenso = numero_por_extenso(dia)
    ano_extenso = ano_por_extenso(ano)

    resultado = (
        dia_extenso
        + " de "
        + meses[mes]
        + " de "
        + ano_extenso
    )

    return resultado


# Programa principal

data = input("Digite uma data (DD/MM/AAAA): ")

resultado = data_por_extenso(data)

print(resultado)
