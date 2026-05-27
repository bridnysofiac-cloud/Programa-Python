
# Programa: Clasificación de compromiso
# Nombre: Bridny Sofia Cabrera Ortiz
# Curso: Fundamentos de Programación
# Codigo fuente: Autoria propia


# Matriz con datos de sesiones
# [ID Cliente, Duración (segundos), Eventos clics]

sesiones = [
    ["C001", 320, 15],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 115, 9],
    ["C005", 250, 2]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe final
print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

# Recorrer matriz
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
    "- Clasificación:", clasificacion)