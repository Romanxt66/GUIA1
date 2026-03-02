acumulador = 0

for numero in range(1,6):
    numero = int(input("Ingrese el precio de su producto: "))
    acumulador = acumulador + numero
print(f"El total de su compra es: ${acumulador}")   