import sqlite3

# Insertar clínicas
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    
    clinicas = [
        (1, "Clínica San Francisco", "Av. 10 de Agosto", "022345678", "Pediatría, Cardiología", "8:00-18:00"),
        (2, "Clínica del Norte", "Av. Eloy Alfaro", "023456789", "Traumatología, Medicina General", "7:00-20:00"),
        (3, "Centro Médico La Carolina", "Av. República", "024567890", "Dermatología, Ginecología", "9:00-17:00"),
        (4, "Clínica Metropolitana", "Av. Mariana de Jesús", "022789456", "Oncología, Cardiología", "24 horas"),
        (5, "Centro de Salud Integral", "Av. 6 de Diciembre", "023698741", "Medicina General, Laboratorio", "8:00-16:00"),
        (6, "Clínica Santa Lucía", "Av. América", "022456123", "Oftalmología, Neurología", "9:00-19:00"),
        (7, "Hospital del Día", "Av. Naciones Unidas", "023147852", "Cirugía, Traumatología", "6:00-22:00"),
        (8, "Clínica Pasteur", "Av. Colón", "022963741", "Pediatría, Ginecología", "8:00-20:00"),
        (9, "Centro Médico Solca", "Av. Granados", "022852963", "Oncología, Radiología", "7:00-18:00"),
        (10, "Clínica Kennedy", "Av. Orellana", "023741852", "Cardiología, Medicina Interna", "24 horas"),
    ]
    
    cursor.executemany(
        "insert into clinicas_particulares values(?, ?, ?, ?, ?, ?)",
        clinicas,
    )

print("Clínicas insertadas!")

# Insertar parques
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    
    parques = [
        (1, "Parque La Carolina", "Av. República y Eloy Alfaro", 67000, "Urbano", 0.0),
        (2, "Parque Bicentenario", "Av. Occidental", 20000, "Recreativo", 0.5),
        (3, "Parque Metropolitano", "Guangüiltagua", 557000, "Natural", 2.0),
        (4, "Parque El Ejido", "Av. Patria", 16000, "Urbano", 0.0),
        (5, "Parque Itchimbía", "Calle Iquique", 54000, "Cultural", 1.0),
        (6, "Parque La Alameda", "Av. Gran Colombia", 6000, "Urbano", 0.0),
        (7, "Parque Inglés", "Av. 6 de Diciembre", 4500, "Recreativo", 0.0),
        (8, "Parque Rumipamba", "Av. Occidental", 32000, "Natural", 1.5),
        (9, "Parque Lineal", "Av. Simón Bolívar", 8000, "Recreativo", 0.0),
        (10, "Parque Equinoccial", "San Antonio de Pichincha", 15000, "Turístico", 3.0),
    ]
    
    cursor.executemany(
        "insert into parques_recreativos values(?, ?, ?, ?, ?, ?)",
        parques,
    )

print("Parques insertados!")