# Lista de amigos con sus edades
amigos = [
    ("joaquin", 50),
    ("fernando", 25),
    ("javier", 30),
    ("florencia", 40),
    ("fernanda", 33)
]

# Ordenamos la lista por edad
amigos_ordenados = sorted(amigos, key=lambda amigo: amigo[1])

# Mostrar la lista ordenada
for amigo in amigos_ordenados:
    print(amigo[0], "-", amigo[1], "años")

    fernando - 25 años
    javier - 30 años
    florencia - 40 años
    fernanda - 33 años
    joaquin - 50 años