class Pessoa:

    def __init__(self, nome, idade, altura, peso):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.peso = peso

    def exibir(self):
        print(self.nome, self.idade, self.altura, self.peso)

    def calcular_imc(self):
        imc = self.peso / (self.altura * self.altura)
        return imc

    def exibir_imc(self):
        print(self.nome, self.calcular_imc())


pessoa1 = Pessoa("João", 20, 1.75, 70)
pessoa2 = Pessoa("Maria", 30, 1.65, 60)
pessoa3 = Pessoa("Pedro", 40, 1.80, 90)


pessoa1.exibir()
pessoa2.exibir()
pessoa3.exibir()


pessoa1.exibir_imc()
pessoa2.exibir_imc()
pessoa3.exibir_imc()


print("IMC João:", pessoa1.calcular_imc())
print("IMC Maria:", pessoa2.calcular_imc())
print("IMC Pedro:", pessoa3.calcular_imc())
