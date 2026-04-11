# EJERCICIO 4

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha = 0

nombre = input("Nombre agente: ")
while not nombre.isalpha():
    nombre = input("Nombre agente: ")

while energia > 0 and tiempo > 0 and cerraduras < 3:

    print(f"\nEnergia:{energia} Tiempo:{tiempo} Cerraduras:{cerraduras}")

    op = input("1 Forzar 2 Hackear 3 Descansar: ")

    if op == "1":
        energia -= 20
        tiempo -= 2
        racha += 1

        if racha == 3:
            alarma = True
        elif not alarma:
            cerraduras += 1

    elif op == "2":
        energia -= 10
        tiempo -= 3
        racha = 0

        for _ in range(4):
            codigo += "A"

        if len(codigo) >= 8:
            cerraduras += 1

    elif op == "3":
        energia = min(100, energia + 15)
        tiempo -= 1
        racha = 0

if cerraduras == 3:
    print("VICTORIA")
else:
    print("DERROTA")
