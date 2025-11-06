from datetime import datetime

def calcularIdade(ano_nascimento):
    data_atual = datetime.now()
    idade = data_atual.year.month.day - ano_nascimento
    return idade

# Obtendo o ano de nascimento do usuário (simulação)
ano_nascimento_usuario = int(input("Digite seu ano de nascimento: ")) 

# Calculando a idade
idade_usuario = calcularIdade(ano_nascimento_usuario)

# Exibindo a idade 
print(f"Você tem {idade_usuario} anos.")