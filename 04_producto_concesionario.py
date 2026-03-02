concesionario = []

for i in range(3):
    print(F"Vehiculo {i+1}")
    marca = input("Ingrese la marca del vehiculo: ")
    modelo = input("Ingrese el modelo del vehiculo: ")
    precio = int(input("Ingrese el precio del vehiculo: "))

 
    temporal={"marca": marca, "modelo": modelo, "precio": precio}
    concesionario.append(temporal)
contador = 0      
for v in concesionario:
    contador += 1
    print(f"Vehiculo {contador} Marca: {v['marca']} Modelo: {v['modelo']} Precio: {v['precio']}")
