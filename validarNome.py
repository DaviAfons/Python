def validar_nome(nome):
    if nome.isalpha(): # Verifica se o nome cotém apenas letras
        return True
    else:
        return False
    
# Função para saudação personalizada
def saudacao(nome):
    return f"Olá, {nome}! Bem-vindo ao nosso programa."
# Função principal
def main():
    print("Bem-vindo ao Programa de Saudção Personalizada!")
    
    # Solicitar o nome do usuário
    nome_usuario = input("Por favor, digite seu nome: ")
    
    # Validar nome
    if validar_nome(nome_usuario):
    # Gerar saudação personalizada 
        mensagem_saudacao = saudacao(nome_usuario)
        print(mensagem_saudacao)
    else:
        print("Nome inválido. Certifique-se de usar apenas letras.")
        # Verificar apenas se o script está sendo executado diretamente
if __name__=="__main__":
    main()
