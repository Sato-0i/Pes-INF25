class Carro:
    def __init__(self, placa: str, modelo: str):
        self.placa = placa
        self.modelo = modelo

    def __repr__(self):
        return f"Carro(placa='{self.placa}', modelo='{self.modelo}')"


class VagaDeEstacionamento:
    def __init__(self, id_vaga: str):
        self.id_vaga = id_vaga
        self.carro_estacionado = None 

    def ocupar_vaga(self, carro_obj: Carro) -> bool:
        if self.carro_estacionado is None:
            self.carro_estacionado = carro_obj
            return True
        return False

    def liberar_vaga(self):
        self.carro_estacionado = None

    def __repr__(self):
        return f"VagaDeEstacionamento(id_vaga='{self.id_vaga}', carro_estacionado={self.carro_estacionado})"


if __name__ == "__main__":
    print("\n--- Teste Exercício 3 ---")
    vaga = VagaDeEstacionamento("A-101")
    
    while True:
        print("\n--- Menu Vaga de Estacionamento ---")
        print("1. Ver estado da vaga")
        print("2. Ocupar vaga")
        print("3. Liberar vaga")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            print(vaga)
        elif opcao == "2":
            if vaga.carro_estacionado is not None:
                print("A vaga já está ocupada!")
            else:
                placa = input("Digite a placa do carro: ")
                modelo = input("Digite o modelo do carro: ")
                carro = Carro(placa, modelo)
                if vaga.ocupar_vaga(carro):
                    print("Carro estacionado com sucesso!")
                else:
                    print("Erro ao ocupar vaga.")
        elif opcao == "3":
            vaga.liberar_vaga()
            print("Vaga liberada com sucesso!")
        elif opcao == "4":
            print("A sair...")
            break
        else:
            print("Opção inválida!")