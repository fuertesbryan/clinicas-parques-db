from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.actividad_mongodb

# Insertar clínicas
coleccion_clinicas = db.clinicas_particulares

clinicas = [
    {"nombre": "Clínica San Francisco", "direccion": "Av. 10 de Agosto", "telefono": "022345678", 
     "especialidades": ["Pediatría", "Cardiología"], "horario": "8:00-18:00"},
    {"nombre": "Clínica del Norte", "direccion": "Av. Eloy Alfaro", "telefono": "023456789", 
     "especialidades": ["Traumatología", "Medicina General"], "horario": "7:00-20:00"},
    {"nombre": "Centro Médico La Carolina", "direccion": "Av. República", "telefono": "024567890", 
     "especialidades": ["Dermatología", "Ginecología"], "horario": "9:00-17:00"},
    {"nombre": "Clínica Metropolitana", "direccion": "Av. Mariana de Jesús", "telefono": "022789456", 
     "especialidades": ["Oncología", "Cardiología"], "horario": "24 horas"},
    {"nombre": "Centro de Salud Integral", "direccion": "Av. 6 de Diciembre", "telefono": "023698741", 
     "especialidades": ["Medicina General", "Laboratorio"], "horario": "8:00-16:00"},
    {"nombre": "Clínica Santa Lucía", "direccion": "Av. América", "telefono": "022456123", 
     "especialidades": ["Oftalmología", "Neurología"], "horario": "9:00-19:00"},
    {"nombre": "Hospital del Día", "direccion": "Av. Naciones Unidas", "telefono": "023147852", 
     "especialidades": ["Cirugía", "Traumatología"], "horario": "6:00-22:00"},
    {"nombre": "Clínica Pasteur", "direccion": "Av. Colón", "telefono": "022963741", 
     "especialidades": ["Pediatría", "Ginecología"], "horario": "8:00-20:00"},
    {"nombre": "Centro Médico Solca", "direccion": "Av. Granados", "telefono": "022852963", 
     "especialidades": ["Oncología", "Radiología"], "horario": "7:00-18:00"},
    {"nombre": "Clínica Kennedy", "direccion": "Av. Orellana", "telefono": "023741852", 
     "especialidades": ["Cardiología", "Medicina Interna"], "horario": "24 horas"},
]

coleccion_clinicas.insert_many(clinicas)
print("Clínicas insertadas!")

# Insertar parques
coleccion_parques = db.parques_recreativos

parques = [
    {"nombre": "Parque La Carolina", "ubicacion": "Av. República y Eloy Alfaro", "area_m2": 67000, 
     "tipo": "Urbano", "precio_entrada": 0.0},
    {"nombre": "Parque Bicentenario", "ubicacion": "Av. Occidental", "area_m2": 20000, 
     "tipo": "Recreativo", "precio_entrada": 0.5},
    {"nombre": "Parque Metropolitano", "ubicacion": "Guangüiltagua", "area_m2": 557000, 
     "tipo": "Natural", "precio_entrada": 2.0},
    {"nombre": "Parque El Ejido", "ubicacion": "Av. Patria", "area_m2": 16000, 
     "tipo": "Urbano", "precio_entrada": 0.0},
    {"nombre": "Parque Itchimbía", "ubicacion": "Calle Iquique", "area_m2": 54000, 
     "tipo": "Cultural", "precio_entrada": 1.0},
    {"nombre": "Parque La Alameda", "ubicacion": "Av. Gran Colombia", "area_m2": 6000, 
     "tipo": "Urbano", "precio_entrada": 0.0},
    {"nombre": "Parque Inglés", "ubicacion": "Av. 6 de Diciembre", "area_m2": 4500, 
     "tipo": "Recreativo", "precio_entrada": 0.0},
    {"nombre": "Parque Rumipamba", "ubicacion": "Av. Occidental", "area_m2": 32000, 
     "tipo": "Natural", "precio_entrada": 1.5},
    {"nombre": "Parque Lineal", "ubicacion": "Av. Simón Bolívar", "area_m2": 8000, 
     "tipo": "Recreativo", "precio_entrada": 0.0},
    {"nombre": "Parque Equinoccial", "ubicacion": "San Antonio de Pichincha", "area_m2": 15000, 
     "tipo": "Turístico", "precio_entrada": 3.0},
]

coleccion_parques.insert_many(parques)
print("Parques insertados!")