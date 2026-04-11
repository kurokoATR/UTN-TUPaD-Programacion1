# EJERCICIO 1

# Nombre
nombre = input("Ingrese su nombre: ")
while not nombre.isalpha() or nombre.strip() == "":
    print("Nombre inválido (solo letras).")
    nombre = input("Ingrese su nombre: ")

# Cantidad
cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Número inválido.")
    cantidad = input("Cantidad de productos: ")
cantidad = int(cantidad)

# Precios
precios = []
for i in range(cantidad):
    precio = input(f"Precio producto {i+1}: ")
    while not precio.replace('.', '', 1).isdigit() or float(precio) <= 0:
        print("Precio inválido.")
        precio = input(f"Precio producto {i+1}: ")
    precios.append(float(precio))

# Descuento
descuento = input("¿Hay descuento? (si/no): ").lower()
while descuento not in ["si", "no"]:
    descuento = input("¿Hay descuento? (si/no): ").lower()

descuento_porcentaje = 10 if descuento == "si" else 0

# Cálculos
total = sum(precios)
total_desc = total * (1 - descuento_porcentaje / 100)
ahorro = total - total_desc
promedio = total / cantidad

# Resultados
print(f"Total sin descuento: ${total:.2f}")
print(f"Total con descuento: ${total_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio: ${promedio:.2f}")
