import psycopg2

def conectar():
    try:
        conexion=psycopg2.connect(
            host="localhost",
            database="empleados",
            user="postgres",
            password=""
        )