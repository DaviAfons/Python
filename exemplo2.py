string1 = "Olá"
string2 = "Mundo"
concatenada = string1 + ", " + string2
print("1. Concatenação:", concatenada)

mensagem = "Python"
primeiraLetra = mensagem[0]
trecho = mensagem[1:4]
print(f"2. Índices e Fatiamento:Primeira letra - {primeiraLetra}, Trecho: {trecho}")

fruta = "Banana"
comprimento = len(fruta)
print(f"3. Comprimento da String é: {comprimento}")

nome = "Charlie"
idade = 22

saudacaoConcat = "Olá, " + nome + "! Você tem " + str(idade) + " anos."

saudacaoFstring = f"Olá, {nome}! Você tem {idade} + anos."

saudacaoFormat = "Olá, {}! Você tem {} anos. ".format(nome, idade)

print("4. Concatenação de Variáveis:", saudacaoConcat)
print("5. Interpolação de Strings (f-string):", saudacaoFstring)
print("6. Método format():", saudacaoFormat) 