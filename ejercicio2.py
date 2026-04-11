# EJERCICIO 2
intentos = 0

while intentos < 3:
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == "alumno" and clave == "python123":
        print("Acceso concedido")
        break
    else:
        print("Error en credenciales")
        intentos += 1

if intentos == 3:
    print("Cuenta bloqueada")
    exit()

# Menú
while True:
    print("\n1 Estado 2 Cambiar clave 3 Mensaje 4 Salir")
    op = input("Opción: ")

    if not op.isdigit():
        continue

    op = int(op)

    if op == 4:
        break

    if op == 1:
        print("Inscripto")

    elif op == 2:
        nueva = input("Nueva clave: ")
        if len(nueva) < 6:
            print("Muy corta")
        else:
            print("Clave cambiada")

    elif op == 3:
        print("Seguí así que vas bien")
