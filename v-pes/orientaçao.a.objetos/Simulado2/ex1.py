#ex1--------------------------------------------------------------------

class Notebook:
    def __init__(self, patrimonio, marca):
        self.patrimonio = patrimonio
        self.marca = marca

    def __repr__(self):
        return "Notebook " + self.patrimonio + " (" + self.marca + ")"


class Bancada:
    def __init__(self, numero):
        self.numero = numero
        self.notebook_atual = None   

    def __repr__(self):
        return "Bancada " + self.numero

    def colocar(self, notebook):
        if self.notebook_atual is None:   
            self.notebook_atual = notebook
            return True
        else:                             
            return False

    def retirar(self):
        self.notebook_atual = None

#ex2--------------------------------------------------------------------

class RegistroDeAbertura:
    def __init__(self, data_hora, descricao):
        self.data_hora = data_hora
        self.descricao = descricao

    def __repr__(self):
        return "Registro de " + self.data_hora

    def resumo(self):
        return self.data_hora + " - " + self.descricao


class Anotacao:
    def __init__(self, texto, autor):
        self.texto = texto
        self.autor = autor

    def __repr__(self):
        return "Anotação de " + self.autor


class Chamado:
    def __init__(self, titulo, data_hora, descricao):
        self.titulo = titulo
        # o Chamado cria o seu próprio registro
        self.registro = RegistroDeAbertura(data_hora, descricao)
        self.anotacoes = []   # começa vazia

    def __repr__(self):
        return "Chamado: " + self.titulo

    def adicionar_anotacao(self, texto, autor):
        nova = Anotacao(texto, autor)   # o Chamado cria a anotação
        self.anotacoes.append(nova)

    def relato(self):
        print("Chamado:", self.titulo)
        print("Abertura:", self.registro.resumo())
        if len(self.anotacoes) == 0:
            print("Ainda não há anotações.")
        else:
            for a in self.anotacoes:
                print("-", a.autor, "escreveu:", a.texto)


print("--- Exercício 1 ---")
nb1 = Notebook("P-1001", "Dell")
nb2 = Notebook("P-1002", "Lenovo")
bancada = Bancada("B-03")

print("Bancada começa sem notebook:", bancada.notebook_atual)

if bancada.colocar(nb1):
    print("Notebook colocado com sucesso!")

if bancada.colocar(nb2):
    print("Notebook colocado com sucesso!")
else:
    print("A bancada já está ocupada.")

print("Notebook na bancada:", bancada.notebook_atual)

bancada.retirar()
print("Depois de retirar:", bancada.notebook_atual)

print()
print("--- Exercício 2 ---")
chamado = Chamado("Projetor sem imagem", "10/03/2026 08:30", "O projetor da sala 12 não liga.")
chamado.relato()

chamado.adicionar_anotacao("Cabo testado, está ok.", "Ana")
chamado.adicionar_anotacao("A lâmpada queimou.", "Bruno")
print()
chamado.relato()