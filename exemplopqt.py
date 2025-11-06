from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget

def clicado():
    label.setText("Botão Clicado!")

# Criar aplicação
app = QApplication([])

# Criar Widget
widget = QWidget()

# Criar layout vertical
layout = QVBoxLayout()

# Criar botão
botao = QPushButton("Clique-Me!")
botao.clicked.connect(clicado)

# Criar rótulo
label = QLabel("Olá, PyQt!")

# Adicionar Widgets ao layout
layout.addWidget(botao)
layout.addWidget(label)

# Definir layout principal do widget
widget.setLayout(layout)

# Exibir a janela
widget.show()

# Executar a Aplicação
app.exec_()
