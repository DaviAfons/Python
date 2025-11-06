import os
# Leitura de arquivos
with open('exemplo.txt', 'r') as arquivoLeitura:
 conteudo = arquivoLeitura.read()
print(f"Conteúdo do arquivo de Leitura: \n{conteudo}")
    
# Escrieva em arquivos
with open('novoArquivo.txt', 'w') as arquivoEscrita:
    arquivoEscrita.write('Este é um novo arquivo')
    
# Trabalhando com Diretórios
diretorioAtual = os.getcwd()
print(f"Diretório atual: {diretorioAtual}")
arquivosDiretorio = os.listdir(diretorioAtual)
print(f"Arquivos no Diretório: {arquivosDiretorio}")