from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.actividad_mongodb

# Crear colecciones (se crean automáticamente al insertar datos)
coleccion_clinicas = db.clinicas_particulares
coleccion_parques = db.parques_recreativos

# Listar colecciones existentes
colecciones = db.list_collection_names()
print("Colecciones en la base de datos:")
print(colecciones)