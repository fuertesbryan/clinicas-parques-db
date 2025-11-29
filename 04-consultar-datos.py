import sqlite3

# Consultar todas las clínicas
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    cursor.execute("select * from clinicas_particulares")
    print("=== CLÍNICAS PARTICULARES ===")
    print(cursor.fetchall())
    print()

# Consultar todos los parques
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    cursor.execute("select * from parques_recreativos")
    print("=== PARQUES RECREATIVOS ===")
    print(cursor.fetchall())
    print()

# Consulta específica: clínicas con cardiología
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    cursor.execute("select nombre, especialidades from clinicas_particulares where especialidades like '%Cardiología%'")
    print("=== CLÍNICAS CON CARDIOLOGÍA ===")
    print(cursor.fetchall())
    print()

# Consulta específica: parques gratuitos
with sqlite3.connect("actividad.db") as con:
    cursor = con.cursor()
    cursor.execute("select nombre, ubicacion from parques_recreativos where precio_entrada = 0")
    print("=== PARQUES GRATUITOS ===")
    print(cursor.fetchall())