# Declaração de variáveis e tipagem dinâmica
estoque = []  # Lista para armazenar os livros

# Função para cadastrar livros
def cadastrar_livro():
    titulo = input("Digite o título do livro: ")  # Tipagem dinâmica: string
    autor = input("Digite o nome do autor: ")
    quantidade = int(input("Digite a quantidade em estoque: "))  # Tipagem dinâmica: int
    
    livro = {"titulo": titulo, "autor": autor, "quantidade": quantidade}
    estoque.append(livro)  # Adiciona o livro à lista
    print(f"\nLivro '{titulo}' cadastrado com sucesso\n")
    
# Função para vender um livro
def vender_livro():
    titulo = input("Digite o título do livro que deseja comprar: ")
    
    for livro in estoque:  # Laço for para buscar o livro no estoque
        if livro["titulo"].lower() == titulo.lower():  # Estrutura if para verificar se o livro existe
            if livro["quantidade"] > 0:  # Verifica se há estoque 
                livro["quantidade"] -= 1  # Reduz o estoque 
                print(f"\nVenda realizada! Restam {livro['quantidade']} unidades de '{livro['titulo']}'\n")
                return
            else: 
                print("\nLivro esgotado!\n")
                return
                
    print("\nLivro não encontrado no estoque!\n")  # Se não encontrar o livro

# Função para exibir o estoque
def mostrar_estoque():
    print("\n=== Estoque Atual ===\n")  # Exibe o estoque
    if not estoque:
        print("Nenhum livro cadastrado.\n")
    else:
        for livro in estoque:  # Laço for para exibir todos os livros cadastrados
            print(f"{livro['titulo']} ({livro['autor']}) - Ano: {livro['quantidade']} | Quantidade: {livro['quantidade']}")
            print()

# Menu de opções usando um laço while
def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Cadastrar Livro")
        print("2 - Vender Livro")
        print("3 - Mostrar Estoque")
        print("4 - Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            vender_livro()
        elif opcao == "3":
            mostrar_estoque()
        elif opcao == "4":
            print("\nSaindo do sistema...")
            break  # Encerra o loop
        else:
            print("\nOpção inválida! Tente novamente.\n")

# Chama o menu
menu()
