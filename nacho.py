# Diccionario de países y sus capitales
capitales = {
    "Bolivia": "La Paz",
    "Colombia": "Bogotá",
    "Ecuador": "Quito",
    "Perú": "Lima",
    "Venezuela": "Caracas",
    "Argentina": "Buenos Aires",
    "Chile": "Santiago",
    "Uruguay": "Montevideo",
    "Paraguay": "Asunción",
    "Brasil": "Brasilia",
    "México": "Ciudad de México",
    "El Salvador": "San Salvador",
    "Honduras": "Tegucigalpa",
    "Nicaragua": "Managua",
    "Costa Rica": "San José",
    "Guatemala": "Guatemala",
    "Cuba": "La Habana",
    "República Dominicana": "Santo Domingo",
    "Panamá": "Panamá",
    "Belice": "Belmopan",
    "Guyana": "Georgetown",
    "Surinam": "Paramaribo",
    "Guyana Francesa": "Cayena",
    "Trinidad y Tobago": "Puerto España"
}

# Ordenamos por nombre de la capital
capitales_ordenadas = sorted(capitales.items(), key=lambda item: item[1])

# Mostramos las capitales ordenadas alfabéticamente
for pais, capital in capitales_ordenadas:
    print(capital, "-", pais)