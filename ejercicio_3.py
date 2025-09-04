# ejercicio_3.py

# Dados dos conjuntos, A y B, escribe un programa en Python que imprima el
# conjunto de los elementos que se encuentran en A o en B, pero no en ambos.
conjunto_A = {1, 2, 3, 4, 5}
conjunto_B = {4, 5, 3, 7, 8}

# Diferencia simétrica de los conjuntos A y B
print(conjunto_A.symmetric_difference(conjunto_B))
