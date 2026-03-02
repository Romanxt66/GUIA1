hay_internet = input("¿El modem tiene las luces encendidad? (si/no): ")
if hay_internet == "si":
    print("Paso 1 el equipo recibe internet")
    luz_roja = input("Alguna de las luces es color ROJO? (si/no): ")
    if luz_roja == "si":
        print("Fallo detectado: Problema en la fibra optica. Llame a soporte.")
    else:
        print("Todo normal: Su conexion esta operando al 100%")
else:
    print("Fallo critico: Verifique el estado de su equipo  ")


