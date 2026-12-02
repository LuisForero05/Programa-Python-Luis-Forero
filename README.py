# Programa-Python-Luis-Forero
# Nombre del estudiante: Luis Angel Forero Quiroga
# Grupo: 213022_1078
# Programa: Ingeniería Electrónica
# Código Fuente: autoría propia en Python Online
# Problema #1 – Nivel de Compromiso

# Matriz de datos de las sesiones
sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 200, 6],
    ["C005", 55, 10]
]

# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Presentacion del informe
print("==========================================")
print(" INFORME DE COMPROMISO DE SESIONES")
print("==========================================")
print("ID Cliente | Duracion | Clics | Clasificacion")
print("------------------------------------------")

# Recorrer la matriz y evaluar cada sesion
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente} | {duracion} seg | {clics} | {clasificacion}")

print("------------------------------------------")
print("Proceso finalizado.")
