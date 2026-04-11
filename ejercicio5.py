# EJERCICIO 5

nombre = input("Nombre del gladiador: ")
while not nombre.isalpha():
    nombre = input("Nombre del gladiador: ")

vida_j = 100
vida_e = 100
pociones = 3

while vida_j > 0 and vida_e > 0:

    print(f"\n{nombre}: {vida_j}HP | Enemigo: {vida_e}HP")

    print("1 Golpe fuerte 2 Ráfaga 3 Curar")
    op = input("Opción: ")

    if op == "1":
        daño = 15
        if vida_e < 20:
            daño *= 1.5
        vida_e -= daño

    elif op == "2":
        for _ in range(3):
            vida_e -= 5

    elif op == "3" and pociones > 0:
        vida_j += 30
        pociones -= 1

    if vida_e > 0:
        vida_j -= 12

if vida_j > 0:
    print("VICTORIA")
else:
    print("DERROTA")
