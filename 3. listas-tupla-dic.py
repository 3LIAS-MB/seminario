# ============================================
# EJERCICIOS CON LISTAS
# ============================================

print("=== EJERCICIOS CON LISTAS ===")

# 1) Lista de compañeros
print("\n1) Lista de compañeros:")
compañeros = ["Juan", "María", "Pedro", "Ana", "Luis"]
print(f"Primer nombre: {compañeros[0]}")
print(f"Último nombre: {compañeros[-1]}")
print(f"Tercer nombre: {compañeros[2]}")

# 2) Manipulación de frutas
print("\n2) Manipulación de frutas:")
frutas = ["manzana", "banana", "pera"]
frutas.append("naranja")
frutas.insert(1, "sandía")  # Segunda posición (índice 1)
print(f"Lista resultante: {frutas}")

# 3) Eliminación de colores
print("\n3) Eliminación de colores:")
colores = ["rojo", "azul", "verde", "amarillo", "azul"]
colores.remove("verde")
color_eliminado = colores.pop()
print(f"Lista final: {colores}")
print(f"Elemento eliminado: {color_eliminado}")

# 4) Slicing con números
print("\n4) Slicing con números:")
números = [10, 20, 30, 40, 50, 60, 70]
tres_primeros = números[:3]
desde_cuarto = números[3:]
saltos_dos = números[::2]
print(f"Tres primeros: {tres_primeros}")
print(f"Desde cuarto: {desde_cuarto}")
print(f"Saltos de 2: {saltos_dos}")

# ============================================
# EJERCICIOS CON TUPLAS
# ============================================

print("\n\n=== EJERCICIOS CON TUPLAS ===")

# 1) Tupla de ciudades
print("\n1) Tupla de ciudades:")
ciudades = ("Buenos Aires", "Córdoba", "Rosario")
print(f"Tupla completa: {ciudades}")
print(f"Tipo: {type(ciudades)}")

# 2) Acceso a colores
print("\n2) Acceso a colores:")
colores_tupla = ("rojo", "verde", "azul", "amarillo")
print(f"Primer color: {colores_tupla[0]}")
print(f"Último color: {colores_tupla[-1]}")
print(f"Colores centrales: {colores_tupla[1:3]}")

# 3) Inmutabilidad de tuplas
print("\n3) Inmutabilidad de tuplas:")
numeros_tupla = (10, 20, 30, 40)
try:
    numeros_tupla[0] = 99  # Esto generará un error
except TypeError as e:
    print(f"Error: {e}")
    print("Las tuplas son inmutables, no se pueden modificar sus elementos")

# 4) Desempaquetado de tupla
print("\n4) Desempaquetado de tupla:")
punto = (5, 9)
x, y = punto
print(f"La coordenada X es: {x}")
print(f"La coordenada Y es: {y}")

# ============================================
# EJERCICIOS CON CONJUNTOS
# ============================================

print("\n\n=== EJERCICIOS CON CONJUNTOS ===")

# 1) Conjunto básico
print("\n1) Conjunto básico:")
conjunto = {1, 2, 3, 4, 5}
conjunto.add(6)
conjunto.add(3)  # No se agregará porque ya existe
print(f"Conjunto final: {conjunto}")
print("El número 3 no se agregó porque los conjuntos no permiten duplicados")

# 2) Eliminar duplicados de lista
print("\n2) Eliminar duplicados:")
nombres = ["Ana", "Luis", "Ana", "Pedro", "Luis", "Marta"]
nombres_unicos = set(nombres)
print(f"Nombres únicos: {nombres_unicos}")
print(f"Cantidad de nombres únicos: {len(nombres_unicos)}")

# 3) Operaciones con conjuntos
print("\n3) Operaciones con conjuntos:")
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}
print(f"Unión A ∪ B: {A | B}")
print(f"Intersección A ∩ B: {A & B}")
print(f"Diferencia A - B: {A - B}")
print(f"Diferencia simétrica A Δ B: {A ^ B}")

# 4) Búsqueda en conjuntos
print("\n4) Búsqueda en conjuntos:")
colores_set = {"rojo", "verde", "azul"}
print(f"'rojo' está en el conjunto: {'rojo' in colores_set}")
print(f"'amarillo' está en el conjunto: {'amarillo' in colores_set}")
print("Las búsquedas son rápidas porque los sets usan tablas hash")

# 5) Materias en común
print("\n5) Materias en común:")
materias_ana = ["Matemática", "Programación", "Inglés", "Bases de Datos"]
materias_luis = ["Programación", "Redes", "Inglés", "Seguridad"]

set_ana = set(materias_ana)
set_luis = set(materias_luis)

print(f"Materias en común: {set_ana & set_luis}")
print(f"Materias exclusivas de Ana: {set_ana - set_luis}")

# ============================================
# EJERCICIOS CON DICCIONARIOS
# ============================================

print("\n\n=== EJERCICIOS CON DICCIONARIOS ===")

# Crear diccionario de libros
libros = {
    "libro1": {
        "título": "Cien años de soledad",
        "autor": "Gabriel García Márquez",
        "año": 1967
    },
    "libro2": {
        "título": "1984",
        "autor": "George Orwell",
        "año": 1949
    },
    "libro3": {
        "título": "El principito",
        "autor": "Antoine de Saint-Exupéry",
        "año": 1943
    }
}

# 1) Diccionario completo
print("\n1) Diccionario completo:")
print(libros)

# 2) Título del segundo libro
print("\n2) Título del segundo libro:")
print(f"Título: {libros['libro2']['título']}")

# 3) Agregar nuevo libro
print("\n3) Agregar nuevo libro:")
libros["libro4"] = {
    "título": "Rayuela",
    "autor": "Julio Cortázar",
    "año": 1963
}

# 4) Cambiar año del primer libro
print("\n4) Cambiar año del primer libro:")
libros["libro1"]["año"] = 1970

# 5) Eliminar tercer libro
print("\n5) Eliminar tercer libro:")
del libros["libro3"]

# 6) Diccionario actualizado
print("\n6) Diccionario actualizado:")
for clave, valor in libros.items():
    print(f"{clave}: {valor}")