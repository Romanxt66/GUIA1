estudiantes=[

{"nombre": "Ana", "nota":90},
{"nombre": "Luis", "nota":50}
]
for persona in estudiantes:
    if persona["nota"] >=60:
        print(f"{persona['nombre']} aprobo")
    else:
        print(f"{persona['nombre']} reprobo")
