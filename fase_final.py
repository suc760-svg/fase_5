
def evaluar_jornada(fila):
    suma_fila = sum(fila[1:])
    if suma_fila > 40:  
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return suma_fila, clasificacion

horas_equipo = [
    ["Pedro", 8, 8, 9, 8, 8],
    ["Daniel", 5, 8, 8, 7, 8],
    ["pablo", 7, 8, 9, 10, 8],
    ["carlos", 8, 4, 6, 8, 7],

]


for fila in horas_equipo:  #
    nombre = fila[0]
    total, clasificacion = evaluar_jornada(fila)
    print(nombre, "- Total horas:", total, "- Jornada:", clasificacion)
