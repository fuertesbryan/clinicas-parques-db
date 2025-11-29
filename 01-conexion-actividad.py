import sqlite3

# Creamos la conexion con la base de datos
con = sqlite3.connect("actividad.db")

print("Conexión exitosa a la base de datos!")

# Siempre cerrar la conexión
con.close()