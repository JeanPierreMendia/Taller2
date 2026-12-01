import numpy as np

#Numpy.clip: me permite limitar valores a un minimo y maximo, si un valor del array supera
#estos limites se sistituye por el limite puesto.

#numpy.rint: para redodndear al entero mas cercano.

cierres = np.loadtxt(
    "data/cierres.csv",
    delimiter=",",
    skiprows=1
)

limites=np.clip(cierres, 95.0,105.0)

limites=np.rint(limites*100)/100

np.savetxt(
    "data/cierre_aceptable.csv",
    limites,
    delimiter=",",
    fmt="%.2f",
    header="cierre",
    comments=""
)
print("Valores originales:")
print(cierres)

print("\nValores modificados:")
print(limites)

print("\nArchivo generado correctamente.")