import pandas as pd

# Criando um DataFrame com um dicionário
data = {'Nome': ['Alice', 'Bob', 'Charlie'],
        'Idade': [25, 30, 22],
        'Cidade': ['A', 'B', 'A']}

df = pd.DataFrame(data)

# Exibindo o DataFrame
print('DataFrame:')
print(df)

# Extraindo a coluna 'Idade'
idades = df['Idade']
print("\nColuna 'Idade':")
print(idades)

# Filtrando Dados
menores_de_30 = df[df['Idade'] < 30]    
print("\nPessoas com Idade menor que 30:")
print(menores_de_30)

# Agrupando e agregando dados
media_por_cidade = df.groupby('Cidade')['Idade'].mean()
print("\nMédia de Idade por Cidade:")
print(media_por_cidade)
