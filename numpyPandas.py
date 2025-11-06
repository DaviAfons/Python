import numpy as np
import pandas as pd

# Criando um array numpy
arr = np.array([10, 20, 30, 40, 50])

# Criando um DataFrame pandas
df = pd.DataFrame({'Valor': arr, 'Dobro': arr * 2})

# Operações matemáticas com numPY
soma = np.sum(arr)
media = np.mean(arr)

print("Array numPy: ")
print(arr)
print("\nDataFrame Pandas: ")
print(df)
print(f"\nSoma com NumPy: {soma}, Média com NumPy: {media}")