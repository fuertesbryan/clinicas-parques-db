import sqlite3

con = sqlite3.connect("actividad.db")
cursor = con.cursor()

# Tabla para Clínicas Particulares
cursor.execute(
    """
    CREATE TABLE if not exists clinicas_particulares
    (id INTEGER primary key, 
     nombre VARCHAR(100),
     direccion VARCHAR(200),
     telefono VARCHAR(15),
     especialidades VARCHAR(200),
     horario VARCHAR(50));
    """
)

# Tabla para Parques Recreativos
cursor.execute(
    """
    CREATE TABLE if not exists parques_recreativos
    (id INTEGER primary key, 
     nombre VARCHAR(100),
     ubicacion VARCHAR(200),
     area_m2 INTEGER,
     tipo VARCHAR(50),
     precio_entrada REAL);
    """
)

con.commit()
con.close()

print("Tablas creadas exitosamente!")