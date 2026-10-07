def embaralhar(texto):

    resultado = ""

    for letra in texto:
        resultado = letra + resultado

    return resultado


palavra = input("Digite uma palavra: ")

print("Palavra embaralhada:", embaralhar(palavra))
