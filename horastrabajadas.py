# Matriz con los recursos y horas trabajadas
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Ana", 8, 9, 8, 10, 9],
    ["Carlos", 7, 8, 7, 8, 7],
    ["Luisa", 9, 10, 9, 8, 9],
    ["Pedro", 6, 7, 8, 7, 6]
]

# Función para calcular horas y clasificar jornada
def calcular_horas(recurso):
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


# Mostrar resultados
print("REPORTE SEMANAL DE HORAS\n")

for recurso in recursos:
    nombre, total, clasificacion = calcular_horas(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("---------------------------")