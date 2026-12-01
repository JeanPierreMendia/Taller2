import numpy as np
from PIL import Image
import time

inicio = time.perf_counter()

imagen = Image.open("data/cria-leopardo-nieves.png")
imagen = np.array(imagen.convert("RGB"))

pixeles = imagen.reshape(-1, 3)

colores, indices, frecuencias = np.unique(
    pixeles,
    axis=0,
    return_inverse=True,
    return_counts=True
)

# Encontrar el color más frecuente
indice_maximo = np.argmax(frecuencias)

print("Color RGB más frecuente:", colores[indice_maximo])
print("Número de apariciones:", frecuencias[indice_maximo])

top_10 = np.argsort(frecuencias)[-10:][::-1]

print("\nLos 10 colores más frecuentes:")

for i in top_10:
    print(colores[i], "- Frecuencia:", frecuencias[i])

# Identificar los píxeles que pertenecen al top 10
mascara = np.isin(indices.ravel(), top_10)

# Reemplazar esos píxeles por azul
pixeles[mascara] = [0, 0, 255]

# Recuperar las dimensiones originales
imagen_modificada = pixeles.reshape(imagen.shape)

# Guardar la nueva imagen
Image.fromarray(imagen_modificada).save(
    "data/leopardo_modificado.png"
)

# Finalizar contador de tiempo
fin = time.perf_counter()

print(f"\nTiempo de ejecución: {fin - inicio:.4f} segundos")