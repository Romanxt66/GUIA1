edad_usuario = int(input("Por favor ingrese su edad en numeros: "))
print("Evaluando permisos de acceso...")
if edad_usuario >= 18:
    print("Acceso concedido,Eres mayor de Edad")
elif edad_usuario >=13:
    print("Eres adolescente necesitas permiso de un tutor")    
else:
    print("Acceso denegado,Eres menor de Edad")
    print("Gracias por usar el sistema")




    