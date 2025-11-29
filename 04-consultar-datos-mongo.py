from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.actividad_mongodb

# Consultar todas las clínicas
coleccion_clinicas = db.clinicas_particulares
print("=== CLÍNICAS PARTICULARES ===")
clinicas = coleccion_clinicas.find()
for clinica in clinicas:
    print(clinica)
print()

# Consultar todos los parques
coleccion_parques = db.parques_recreativos
print("=== PARQUES RECREATIVOS ===")
parques = coleccion_parques.find()
for parque in parques:
    print(parque)
print()

# Consulta específica: clínicas con cardiología
print("=== CLÍNICAS CON CARDIOLOGÍA ===")
clinicas_cardio = coleccion_clinicas.find({"especialidades": "Cardiología"})
for clinica in clinicas_cardio:
    print(f"Nombre: {clinica['nombre']}")
    print(f"Especialidades: {clinica['especialidades']}")
    print()

# Consulta específica: parques gratuitos
print("=== PARQUES GRATUITOS ===")
parques_gratis = coleccion_parques.find({"precio_entrada": 0.0})
for parque in parques_gratis:
    print(f"Nombre: {parque['nombre']}")
    print(f"Ubicación: {parque['ubicacion']}")
    print()