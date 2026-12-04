# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: María Camila Holguín Chaux
# Problema 3: Gestión de inventarios y reabastecimiento
# Programa académico: Ingeniería Industrial

# Creación de la matriz de inventario
inventario = [
    ["A001", "Resmas de papel", 10, 25],
    ["A002", "Esferos", 50, 30],
    ["A003", "Carpetas", 15, 15],
    ["A004", "Marcadores", 5, 20],
    ["A005", "Cuadernos", 0, 10]
]

# Función para calcular la cantidad de unidades a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir

# Presentación del encabezado de resultados
print ("GESTIÓN DE INVENTARIOS Y REABASTECIMIENTO")
print ("-----------------------------------------")

# Recorrdio de la matriz de inventarios
for articulo in inventario:
    codigo = articulo [0]
    nombre = articulo [1]
    stock_actual = articulo [2]
    stock_minimo = articulo [3]

    # Llamado a la función de reabastecimiento
    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Presentación de los resultados
    print (f"Artículo: {nombre}")
    print (f"Cantidad a solicitar:{cantidad_pedir} unidades")
    print ("-----------------------------------------")
