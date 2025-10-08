# Lista de pacientes con su diagnóstico
pacientes = [
    {"nombre": "Ana Pérez", "edad": 28, "diagnostico": "Ansiedad"},
    {"nombre": "Luis Gómez", "edad": 35, "diagnostico": "Depresión"},
    {"nombre": "Carla Rodríguez", "edad": 22, "diagnostico": "Trastorno de estrés postraumático"},
    {"nombre": "Juan Martínez", "edad": 40, "diagnostico": "Trastorno bipolar"},
    {"nombre": "Sofía López", "edad": 30, "diagnostico": "Ansiedad"},
    {"nombre": "Miguel Torres", "edad": 27, "diagnostico": "Depresión"},
    {"nombre": "Florencia Díaz", "edad": 33, "diagnostico": "Trastorno obsesivo-compulsivo"},
    {"nombre": "Diego Fernández", "edad": 45, "diagnostico": "Trastorno bipolar"},
    {"nombre": "Valentina Ruiz", "edad": 29, "diagnostico": "Ansiedad"},
    {"nombre": "Martín Sánchez", "edad": 38, "diagnostico": "Depresión"}
]

# Filtrar pacientes menores de 30 años con diagnóstico de Depresión
print("Pacientes menores de 30 años con diagnóstico de Depresión:")
for paciente in pacientes:
    if paciente["edad"] < 30 and paciente["diagnostico"] == "Depresión":
        print(paciente["nombre"], "-", paciente["edad"], "años")
