from flask import Flask
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host='mysql-db',
            user='root',
            password='rootpassword',
            database='testdb'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

@app.route('/')
def hello_world():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 'Hello, World!'")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return f"Conexión exitosa a la base de datos. Resultado consulta: {result[0]}"
    else:
        return "No se pudo conectar a la base de datos"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
