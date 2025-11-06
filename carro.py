class Carro:
    def __init__(self, modelo, cor):
        self.modelo = modelo
        self.cor = cor
        self.velocidade = 0
        
    def acelerar(self, incremento):
        self.velocidade += incremento
        print(f"O carro está agora a {self.velocidade} km/h.")
        
    def frear(self, decremento): 
            self.velocidade -= decremento
            print(f"O carro diminuiu para {self.velocidade} km/h.") 
class carroEsportivo(Carro):
    def __init__(self, modelo, cor, turbo = True):
         super().__init__(modelo, cor)
         self.turbo = turbo
         
    def ativarTurbo(self):
        if self.turbo:
            print("Turbo ativado!")
            self.acelerar(20)
        else:
            print("Esse carro não tem turbo")       
meuCarro= Carro(modelo="Fusca", cor="Azul")

def exibirInfo(carro):
    print(f"Modelo: {carro.modelo}, cor {carro.cor}")
    
carroGenerico = Carro(modelo = "Genérico", cor = "preto")
carro_esportivo  = carroEsportivo(modelo = "Esportivo", cor = "prata")
    


meuCarro.acelerar(30)
meuCarro.frear(10)


                 
meuCarroEsportivo = carroEsportivo(modelo ="Uno Mille", cor = "Vermelho")
meuCarroEsportivo.acelerar(50)
meuCarroEsportivo.ativarTurbo()

    
exibirInfo(carroGenerico)
exibirInfo(carro_esportivo)