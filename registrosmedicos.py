# Contadores
especialistas = 0
residentes = 0

# Cantidad de médicos
while True:
    try:
        cantidad = int(input("Ingrese la cantidad de médicos a registrar: "))
        if cantidad > 0:
            break
        else:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
    except:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

# Registro de médicos
for i in range(cantidad):

    print("\nRegistro médico", i + 1)

    # Nombre profesional
    while True:
        nombre = input("Ingrese nombre profesional: ")

        if len(nombre) >= 6 and " " not in nombre:
            break
        else:
            print("Nombre inválido. Debe tener al menos 6 caracteres y no contener espacios.")

    # Experiencia clínica
    while True:
        try:
            experiencia = int(input("Ingrese años de experiencia: "))

            if experiencia > 0:
                break
            else:
                print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
        except:
            print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")

    # Clasificación
    if experiencia > 5:
        print("Clasificación: Especialista Senior")
        especialistas += 1
    else:
        print("Clasificación: Residente Junior")
        residentes += 1

# Resumen final
print("\nResumen del sistema")
print("¡El hospital cuenta con", especialistas,
      "Especialistas Senior y", residentes,
      "Residentes Junior! ¡Sistema listo para operar!")