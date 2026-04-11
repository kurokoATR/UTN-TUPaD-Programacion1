# EJERCICIO 3

lunes = ["", "", "", ""]
martes = ["", "", ""]

operador = input("Nombre operador: ")
while not operador.isalpha():
    operador = input("Nombre operador: ")

while True:
    print("\n1 Reservar 2 Cancelar 3 Ver 4 Resumen 5 Salir")
    op = input("Opción: ")

    if not op.isdigit():
        continue

    op = int(op)

    if op == 5:
        break

    dia = input("1 Lunes 2 Martes: ")
    agenda = lunes if dia == "1" else martes

    if op == 1:
        nombre = input("Paciente: ")
        if nombre in agenda:
            print("Ya existe")
        else:
            for i in range(len(agenda)):
                if agenda[i] == "":
                    agenda[i] = nombre
                    break
            else:
                print("Sin cupos")

    elif op == 2:
        nombre = input("Paciente: ")
        if nombre in agenda:
            agenda[agenda.index(nombre)] = ""
        else:
            print("No encontrado")

    elif op == 3:
        for i, turno in enumerate(agenda):
            print(f"Turno {i+1}: {turno if turno else '(libre)'}")

    elif op == 4:
        print("Lunes ocupados:", sum(1 for x in lunes if x))
        print("Martes ocupados:", sum(1 for x in martes if x))
