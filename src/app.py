import os
import time
import pymysql
from flask import Flask, render_template

app = Flask(__name__)

def get_db_connection():
    """Attempt to connect to the MySQL database with simple retries."""
    retries = 5
    while retries > 0:
        try:
            conn = pymysql.connect(
                host=os.environ.get('DB_HOST', 'db'),
                user=os.environ.get('DB_USER', 'root'),
                password=os.environ.get('DB_PASSWORD', 'root'),
                database=os.environ.get('DB_NAME', 'mydb'),
                cursorclass=pymysql.cursors.DictCursor,
                connect_timeout=5
            )
            return conn, "¡Conexión establecida exitosamente con la base de datos MySQL!"
        except Exception as e:
            retries -= 1
            time.sleep(2)
            if retries == 0:
                return None, f"Error de conexión: {str(e)}"

@app.route('/')
def hello():
    conn, status = get_db_connection()
    connected = conn is not None
    if conn:
        conn.close()
    return render_template('index.html', status=status, connected=connected)

if __name__ == '__main__':
    # Run the Flask app on all interfaces inside the Docker container
    app.run(host='0.0.0.0', port=5000)
