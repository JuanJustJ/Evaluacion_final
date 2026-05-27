# Sesiones de cliente por matriz

sesiones = 
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 80, 1]

def clasificar_compromisoweb(duracion, clics):

    # Clasificaciones segun el tiempo y los clics
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("INFORME DE COMPROMISO")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar la función
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar resultados
    print("Cliente:", id_cliente,
          "| Duración:", duracion, "seg",
          "| Clics:", clics,
          "| Clasificación:", clasificacion)
