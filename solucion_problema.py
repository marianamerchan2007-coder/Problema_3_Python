# Estudiante: Yisell Mariana Merchan Buitrago
# Grupo: 213022_485
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de datos
# Código Fuente: autoría propia
# Problema 3

# Definir la matriz con los datos de código, nombre, stock actual y stock mínimo requerido
matriz = [
  ["001", "PC", 9, 12],
  ["002", "Tablet", 20, 15],
  ["003", "Teclado", 16, 20],
  ["004", "Mouse", 17, 18],
  ["005", "Impresora", 22, 22],
  ["006", "Video Beam", 25, 21],
  ["007", "Audífonos", 22, 25],
  ["008", "Cámara", 15, 24]
]

def cantidad_a_pedir(matriz):
  """Calcula la cantidad de artículos a pedir según el stock actual y el stock mínimo requerido"""

  cantidad = []  # Lista de cantidades a pedir

  for i in range(0, 8): 

    if matriz[i][2] < matriz[i][3]:  # Stock actual < Stock mínimo requerido
      resultado = matriz[i][3] - matriz[i][2]

    else:  # Stock actual >= Stock mínimo requerido
      resultado = 0
      
    cantidad.append(resultado)

  return cantidad   # Devuelve la lista de cantidades


cantidades = cantidad_a_pedir(matriz)


print(f"\n{'Nombre de artículo':<25} {'Cantidad a pedir'}\n")

# Imprime el nombre del artículo y la cantidad a pedir para cada artículo
for i in range(0, 8):
  print(f"{matriz[i][1]:<38}  {cantidades[i]}")
  
