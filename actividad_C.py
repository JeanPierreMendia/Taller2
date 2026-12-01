import numpy as np
from tqdm import tqdm

cantidad = 100
matrices = np.random.randint(1, 10, size=(cantidad, 3, 3))

# Calcular el número total de multiplicaciones
total = cantidad * (cantidad - 1) // 2


resultados = []

# Crear barra de progreso
with tqdm(total=total, desc="Multiplicando matrices") as barra:

    # Recorrer todas las matrices
    for i in range(cantidad):

        # Recorrer las matrices posteriores
        for j in range(i + 1, cantidad):

            # Multiplicar las dos matrices
            resultado = np.dot(matrices[i], matrices[j])

            # Guardar el resultado
            resultados.append(resultado)

            barra.update(1)

# Mostrar información final
print("\nTotal de matrices:", cantidad)
print("Multiplicaciones realizadas:", len(resultados))

print("\nPrimera matriz:")
print(matrices[0])

print("\nSegunda matriz:")
print(matrices[1])

print("\nResultado de la primera multiplicación:")
print(resultados[0])