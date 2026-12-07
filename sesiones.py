def clasificar_compromiso(duracion, clics):
    """
    Evalúa y retorna el nivel de compromiso de una sesión
    según su duración (en segundos) y número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones e imprime el informe con el
    ID del cliente y su clasificación final de compromiso.
    """
    print("=== INFORME DE NIVEL DE COMPROMISO POR SESIÓN ===")
    print(f"{'ID Cliente':<15} {'Clasificación':<15}")
    print("-" * 32)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {nivel:<15}")


# Datos iniciales tomados de tu matriz
# Formato: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
sesiones = [
    [1, 1200, 20],
    [2, 50, 60],
    [3, 160, 30],
    [4, 800, 2],
    [5, 4000, 50],
    [6, 180, 8],
]

# Ejecución del programa
if __name__ == "__main__":
    generar_informe(sesiones)
