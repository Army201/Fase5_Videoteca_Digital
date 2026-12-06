
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Grupo: 213022A_2204
# Fase 5 - Evaluacion Final POA
# Problema 4: Videoteca digital

# Matriz con informacion de los titulos
# Formato: [Titulo, Anio, Calificacion, Genero]

videoteca = [
    ["Interestelar", 2014, 9.0, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Dune", 2021, 8.2, "Ciencia ficcion"],
    ["Avatar", 2009, 7.8, "Fantasia"],
    ["Spider-Man: No Way Home", 2021, 8.3, "Accion"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["El origen", 2010, 8.8, "Ciencia ficcion"]
]

# Criterios de popularidad y actualidad
calificacion_minima = 8
anio_limite = 2020


# Funcion para contar los titulos que cumplen los criterios
def contar_titulos(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador += 1

    return contador


# Programa principal
print("======================================")
print("       INFORME DE VIDEOTECA DIGITAL")
print("======================================")

print("\nTitulos registrados:")

for pelicula in videoteca:
    print("Titulo:", pelicula[0])
    print("Anio:", pelicula[1])
    print("Calificacion:", pelicula[2])
    print("Genero:", pelicula[3])
    print("--------------------------------------")

# Llamado de la funcion
total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

# Mostrar resultado
print("\nRESULTADO DEL ANALISIS")
print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)
print("Total de titulos que cumplen los criterios:", total)
