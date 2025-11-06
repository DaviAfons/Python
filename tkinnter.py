import tkinter as tk
def clicado():
    label.config(text = "Botão Clicado!")
    
# Criar janela
janela = tk.Tk()
janela.title("Exemplo Tkinter")

# Criar botão
botao = tk.Button(janela, text = "Clique-me!", command = clicado)
botao.pack()

# Criar Rótulo
label = tk.Label(janela, text ="Olá, Tkinter!")
label.pack()

# Iniciar loop da interface gráfica
janela.mainloop()    