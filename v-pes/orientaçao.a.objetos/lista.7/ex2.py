class CPU:
    def __init__(self, fabricante: str, modelo: str):
        self.fabricante = fabricante
        self.modelo = modelo

    def __repr__(self):
        return f"CPU(fabricante='{self.fabricante}', modelo='{self.modelo}')"


class Computador:
    def __init__(self, tipo: str, fabricante_cpu: str, modelo_cpu: str):
        self.tipo = tipo
        self.cpu = CPU(fabricante_cpu, modelo_cpu)

    def __repr__(self):
        return f"Computador(tipo='{self.tipo}', cpu={self.cpu})"


if __name__ == "__main__":
    print("\n--- Teste Exercício 2 ---")
    pc = Computador("Desktop", "Intel", "i7-12700K")
    print(pc)
    print(f"Fabricante da CPU: {pc.cpu.fabricante}")
    print(f"Modelo da CPU: {pc.cpu.modelo}")