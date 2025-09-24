# Llampa Ismael Abel, LU: 1727
# Mamamní Elias Braulio, LU: 2141 

# Ejecutar con "python eje4-cvs-seminario.py" 

import csv
import json

# Creamos el archivo CSV con los productos
productos = [
    {"id": 1, "nombre_producto": "Laptop", "precio": 1500},
    {"id": 2, "nombre_producto": "Mouse", "precio": 500},
    {"id": 3, "nombre_producto": "Teclado", "precio": 800}
]

# Guardamos los productos en productos.csv
with open("productos.csv", "w", newline="", encoding="utf-8") as archivo_csv:
    escritor = csv.writer(archivo_csv)
    escritor.writerow(["id", "nombre_producto", "precio"])
    for producto in productos:
        escritor.writerow([producto["id"], producto["nombre_producto"], producto["precio"]])

print("-> Archivo productos.csv creado")

# Leemos productos.csv
productos_con_iva = []
with open("productos.csv", "r", encoding="utf-8") as archivo_csv:
    lector = csv.DictReader(archivo_csv)
    for fila in lector:
        precio = float(fila["precio"])
        precio_con_iva = round(precio * 1.21, 2)   # Calculamos IVA (21%)
        productos_con_iva.append({
            "nombre": fila["nombre_producto"],
            "precio_original": precio,
            "precio_con_iva": precio_con_iva
        })

# Guardamos el resultado en JSON
with open("productos_con_iva.json", "w", encoding="utf-8") as archivo_json:
    json.dump(productos_con_iva, archivo_json, indent=4, ensure_ascii=False)

print("-> Archivo productos_con_iva.json creado")
