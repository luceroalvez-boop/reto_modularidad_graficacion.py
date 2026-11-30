import matplotlib.pyplot as plt
import random

def simular_decisiones(veces):
    opciones = ["izquierda", "derecha"]
    datos = []
    for _ in range(veces):
        datos.append(random.choice(opciones))
    return datos

def graficar_resultados(datos):
    plt.hist(datos, bins=2, edgecolor="black")
    plt.title("Histograma de decisiones")
    plt.xlabel("Decision")
    plt.ylabel("Frecuencia")
    plt.show()
    
datos_decisiones = simular_decisiones(100)
graficar_resultados(datos_decisiones)