# Ficha clínica como un texto largo
ficha = """
Consultó con un neurólogo particular por dificultades atencionales inicialmente el año pasado, usó Ritalin 10 mg/día por 1 mes pero no siguió tomándolo pq no sintió mucho efecto. 
Luego consultó con Psiquiatra quien le dg. un TAG y le dejó un Escitalopram que tomó por 3 meses y luego suspendió.
3 meses de psicoterapia con Ps. Domi Saavedra, hace 1-2 semanas le sugirió consultar con un médico. 

Labilidad emocional
No se siente suficiente capaz 
1 episodio de disnea de 1 min de duración aproximadamente. 
Palpitaciones y angina recurrente previo a quedarse dormida. 
Ánimo 5/10 durante el último mes. Antes 7/10 previo a pediatría.
Hobbies: series. Deporte no.
Ha dejado de ver series desde hace 1 mes, lanzaban capítulos semanalmente y ahora la dejó de lado. No tiene tanto interés como antes.
Pareja no tiene y nunca ha pololeado. No tiene mucho interés.
Apetito aumentado, come más golosinas/galletas que antes. A veces sin hambre. Siempre ha intentado hacer dieta pero nunca ha logrado seguirlo bien.

Sueño: hipersomnolencia, se queda dormida en el bus, en la micro. usó armodafinilo también un tiempo pero le dieron palpitaciones.
Concentración, atención y memoria:
Ideación suicida: el año pasado tuvo ideas de muerte, sin planificación. 
Quiebre de amistad el año pasado y mal rendimiento en Pediatría pregrado.  Arrendando en Temuco estar sola todo sumó. 
Sin alteraciones de la sensopercepción.
“Cómo me perciben los demás” Se cuestiona cómo decir comentarios que no eran los correctos, se cuestiona cómo saludar
"""

# Palabras clave relacionadas con síntomas atencionales
palabras_clave = ["atención", "concentración", "dificultades atencionales", "distraida", "dispersa", "mal rendimiento"]

# Buscar las frases o líneas que contienen las palabras clave
sintomas_atencionales = []

# Recorremos línea por línea
for linea in ficha.split("\n"):
    for palabra in palabras_clave:
        if palabra.lower() in linea.lower():
            sintomas_atencionales.append(linea.strip())
            break  # Evita repetir la misma línea si tiene varias palabras clave

# Mostrar los síntomas encontrados
print("Síntomas atencionales encontrados:")
for sintoma in sintomas_atencionales:
    print("-", sintoma)
# Ficha clínica como texto
ficha = """
Consultó con un neurólogo particular por dificultades atencionales inicialmente el año pasado, usó Ritalin 10 mg/día por 1 mes pero no siguió tomándolo pq no sintió mucho efecto. 
Luego consultó con Psiquiatra quien le dg. un TAG y le dejó un Escitalopram que tomó por 3 meses y luego suspendió.
3 meses de psicoterapia con Ps. Domi Saavedra, hace 1-2 semanas le sugirió consultar con un médico. 

Labilidad emocional
No se siente suficiente capaz 
1 episodio de disnea de 1 min de duración aproximadamente. 
Palpitaciones y angina recurrente previo a quedarse dormida. 
Ánimo 5/10 durante el último mes. Antes 7/10 previo a pediatría.
Hobbies: series. Deporte no.
Ha dejado de ver series desde hace 1 mes, lanzaban capítulos semanalmente y ahora la dejó de lado. No tiene tanto interés como antes.
Pareja no tiene y nunca ha pololeado. No tiene mucho interés.
Apetito aumentado, come más golosinas/galletas que antes. A veces sin hambre. Siempre ha intentado hacer dieta pero nunca ha logrado seguirlo bien.

Sueño: hipersomnolencia, se queda dormida en el bus, en la micro. usó armodafinilo también un tiempo pero le dieron palpitaciones.
Concentración, atención y memoria:
Ideación suicida: el año pasado tuvo ideas de muerte, sin planificación. 
Quiebre de amistad el año pasado y mal rendimiento en Pediatría pregrado.  Arrendando en Temuco estar sola todo sumó. 
Sin alteraciones de la sensopercepción.
“Cómo me perciben los demás” Se cuestiona cómo decir comentarios que no eran los correctos, se cuestiona cómo saludar
Se le queda harto el fonendo, muy distraida y dispersa.
Mal académicamente con su capacidad de aprender y conocer contenidos. No siente que su desempeño fuera el mejor.
"""

# Palabras clave para síntomas de atención y TDAH
palabras_clave = [
    "distraida", "dispersa", "rendimiento", "aprender", "concentrar", "impulsividad",
    "no presta atención", "dificultad para mantener la atención",
    "parece no escuchar", "no sigue instrucciones", "dificultad para organizar",
    "evita tareas", "pierde objetos", "olvidadizo",
    "mueve manos", "mueve pies", "dificultad para permanecer sentado",
    "corre", "trepa", "habla en exceso", "responde antes", "interrumpe",
    "actúa como si estuviera motorizado", "dificultad para entretenerse"
]

# Buscar líneas que contengan palabras clave
sintomas_atencionales = []

for linea in ficha.split("\n"):
    linea = linea.strip()
    for palabra in palabras_clave:
        if palabra.lower() in linea.lower():
            sintomas_atencionales.append(linea)
            break  # Evita duplicados si hay varias palabras clave en la misma línea

# Mostrar resultados
print("Síntomas atencionales y de impulsividad encontrados:")
for sintoma in sintomas_atencionales:
    print("-", sintoma)

