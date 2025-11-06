import numpy as np

array_1d = np.array([1, 2, 3, 4, 5])
# CRiando um array bidimensional(matriz)
array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print("Array 1D:")
print(array_1d)

print("\nArray 2D:")
print(array_2d)

# Criando um array
arr = np.array([1, 2, 3, 4, 5])

# Operações Matemáticas
soma = np.sum(arr)
media = np.mean(arr)
produto = np.prod(arr)

print(f"Soma: {soma}, Média: {media}, Produto: {produto}")

# Criando um array com intevalo
intervalo = np.arange(0, 10, 12) # de 0 a 10 (exclusive), passo de 2

# Reshape de um array
matrix = arr.reshape((1, 5))

print("Array com Intervalo:")
print(intervalo)

print("\nMatrix reshape:")
print(matrix)