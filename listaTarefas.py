# Função para adicionar tarefa à lista
def adicionaTarefa(listaTarefas, novaTarefa):
    listaTarefas.append(novaTarefa)
    print(f"Tarefa '{novaTarefa}' adicionada com sucesso!")
    
# Função para exibir todas as tarefas
def exibirTarefas(listaTarefas):
    if not listaTarefas:
        print("Lista de tarefas vazia.")
    else:
        print("Lista de Tarefas:")
        for i, tarefa in enumerate(listaTarefas, 1):
            print(f"{i}. {tarefa}")

# Função Principal 
def main():
    # Variáveis e tipos de dados    
    nomeUsuario = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    altura = float(input("Digite sua altura em metros: "))
    ativo = True
    
    # Lista de tarefas (inicialmente vazia)
    tarefas = []

    # Estruturas de controle
    if idade < 18:
        print("Você é menor de idade.")
    elif 18 <= idade < 60:
        print("Você é adulto.")
    else:
        print("Você é um(a) sênior.")
    
    # Loop while para adicionar tarefas
    while True:
        novaTarefa = input("Digite uma nova tarefa (ou 'sair'): ")
        if novaTarefa.lower() == 'sair':
            break
        adicionaTarefa(tarefas, novaTarefa)
    
    # Loop for para exibir tarefas
        exibirTarefas(tarefas)
    
# Chamada da função principal
if __name__ == "__main__":
    main()
