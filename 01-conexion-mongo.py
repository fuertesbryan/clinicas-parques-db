# pip install pymongo
from pymongo import MongoClient

# Conexión a MongoDB
client = MongoClient('mongodb://localhost:27017/')

# Crear/conectar a la base de datos
db = client.actividad_mongodb

print("Conexión exitosa a MongoDB")
print(f"Base de datos: {db.name}")