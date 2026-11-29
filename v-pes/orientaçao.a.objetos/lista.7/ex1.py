class MarcadorDePagina:
    def __init__(self, pagina_atual: int):
        self.pagina_atual = pagina_atual

    def __repr__(self):
        return f"MarcadorDePagina(pagina_atual={self.pagina_atual})"


class Livro:
    def __init__(self, titulo: str, total_de_paginas: int):
        self.titulo = titulo
        self.total_de_paginas = total_de_paginas
        self.marcador = None 

    def adicionar_marcador(self, pagina: int):
        if self.marcador is None:
            self.marcador = MarcadorDePagina(pagina)
        else:
            self.marcador.pagina_atual = pagina

    def __repr__(self):
        return f"Livro(titulo='{self.titulo}', total_de_paginas={self.total_de_paginas}, marcador={self.marcador})"


if __name__ == "__main__":
    print("--- Teste Exercício 1 ---")
    livro1 = Livro("O Senhor dos Anéis", 500)
    print(livro1)  

    livro1.adicionar_marcador(45)
    print(livro1)  

    livro1.adicionar_marcador(120)
    print(livro1)  