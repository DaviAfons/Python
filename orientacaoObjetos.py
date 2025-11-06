class Funcionario:
    def __init__(self, nome, salario):
        self.nome, self.salario = nome, salario
        
    def calcularBonificacao(self):
            return 0.1 * self.salario
    
    def __str__(self):
          return f"{self.__class__.__name__}: {self.nome}, Salário: {self.salario}"
      
      
class Gerente(Funcionario):
    def __init__(self, nome, salario, setor):
        super().__init__(nome, salario)
        self.setor = setor
        
    def calcularBonificacao(self):
        return super().calcularBonificacao() + 500
    
    def __str__(self):
        return f"{super().__str__()}, Setor: {self.setor}"
    
    
class Desenvolvedor(Funcionario):
     def __init__(self, nome, salario, linguagem):
        super().__init__(nome, salario)
        self.linguagem = linguagem
        
     def __str__(self):
            return f"{super().__str__()}, Linguagem: {self.linguagem}"
        
        
def main():
    func1 = Funcionario("Alice", 5000)
    ger1 = Gerente("Bob", 8000, "TI")
    dev1 = Desenvolvedor("Charlie", 6000, "Python")
        
    print(func1.calcularBonificacao())
    print(ger1.calcularBonificacao())
                           
    print(func1)
    print(ger1)
    print(dev1)
    
    
if __name__ == "__main__":
        main()