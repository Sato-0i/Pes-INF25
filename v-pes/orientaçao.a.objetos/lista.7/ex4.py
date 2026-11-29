class ContratoDeTrabalho:
    def __init__(self, salario_bruto: float, percentual_impostos: float):
        self.salario_bruto = salario_bruto
        self.percentual_impostos = percentual_impostos

    def valor_impostos(self) -> float:
        return self.salario_bruto * self.percentual_impostos

    def __repr__(self):
        return f"ContratoDeTrabalho(salario_bruto={self.salario_bruto}, percentual_impostos={self.percentual_impostos})"


class Funcionario:
    def __init__(self, nome: str, cargo: str, salario_bruto: float, percentual_impostos: float):
        self.nome = nome
        self.cargo = cargo
        self.contrato = ContratoDeTrabalho(salario_bruto, percentual_impostos)

    def salario_liquido(self) -> float:
        bruto = self.contrato.salario_bruto
        impostos = self.contrato.valor_impostos()
        return bruto - impostos

    def __repr__(self):
        return f"Funcionario(nome='{self.nome}', cargo='{self.cargo}', contrato={self.contrato})"


if __name__ == "__main__":
    print("\n--- Teste Exercício 4 ---")
    func = Funcionario("Ana Silva", "Desenvolvedora", 5000.0, 0.11)
    
    while True:
        print("\n--- Menu Funcionário ---")
        print("1. Ver dados do funcionário e contrato")
        print("2. Ver salário bruto")
        print("3. Ver valor dos impostos")
        print("4. Ver salário líquido")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            print(func)
        elif opcao == "2":
            print(f"Salário Bruto: R$ {func.contrato.salario_bruto:.2f}")
        elif opcao == "3":
            print(f"Valor dos Impostos: R$ {func.contrato.valor_impostos():.2f}")
        elif opcao == "4":
            print(f"Salário Líquido: R$ {func.salario_liquido():.2f}")
        elif opcao == "5":
            print("A sair...")
            break
        else:
            print("Opção inválida!")