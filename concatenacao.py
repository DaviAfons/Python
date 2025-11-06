string1 = "Olá"
string2 = "mundo"

concatenada = string1 + ", " + string2
print (concatenada)

mensagem = "Python"
primeiraLetra = mensagem[0]
trecho = mensagem[1:4]
print(f"Primeira letra: {primeiraLetra}, Trecho: {trecho}")

fruta = "Banana"
comprimento = len(fruta)
print(f"O comprimento da string é: {comprimento}")

nome = "Alice"
idade = 25
saudacao = "Olá, " + nome + "! Você tem " + str(idade) + " anos."

print (saudacao)

produto = "Laptop"
preco = 1200.50
mensagem = "O {} custa {:.2f} doláres.".format(produto, preco)
print(mensagem)