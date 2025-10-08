import mysql.connector
from flask import Flask, render_template, request

app = Flask(__name__)

# --- Configuración de la Conexión a MySQL ---
DB_CONFIG = {
   'user': 'tu_usuario_mysql',           # Ej: 'root'
    'password': 'tu_contraseña_mysql',    # ¡No la compartas!
    'host': 'localhost',                  # O la IP de tu servidor
    'database': 'portafolio_db'
}

def obtener_habilidades():
    """Función para conectar y obtener los datos de habilidades."""
    try:
        # 1. Establecer la conexión
        cnx = mysql.connector.connect(**DB_CONFIG)
        cursor = cnx.cursor(dictionary=True) # Usamos dictionary=True para obtener resultados como diccionarios

        # 2. Ejecutar la consulta SQL
        query = "SELECT nombre, descripcion FROM Habilidades ORDER BY orden ASC"
        cursor.execute(query)

        # 3. Obtener todos los resultados
        habilidades = cursor.fetchall()

        return habilidades

    except mysql.connector.Error as err:
        print(f"Error al conectar a MySQL: {err}")
        return []
    finally:
        # 4. Cerrar la conexión y el cursor
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'cnx' in locals() and cnx.is_connected():
            cnx.close()


@app.route('/')
def index():
    # Llama a la función para obtener los datos
    datos_habilidades = obtener_habilidades()
    
    # Renderiza la plantilla HTML y le pasa la lista de habilidades
    return render_template('index.html' , habilidades = datos_habilidades)

@app.route('/acerca')
def acerca():
    return render_template("acercademi.html")

@app.route('/contacto')
def contacto():
    return render_template("contacto.html")

@app.route('/proyectos')
def proyectos():
    return render_template("proyectos.html")


@app.route('/imc')
def imc():
    # Renderiza el archivo index.html.
    return render_template('imc.html')

@app.route('/calcular_imc', methods=['POST'])
def calcular_imc():
    # Obtiene los datos del formulario HTML
    peso = float(request.form['peso'])
    altura = float(request.form['altura']) / 100
    imc = peso / (altura ** 2)

    # Devuelve el resultado al navegador.
    # render_template puede pasar variables a la plantilla HTML.
    return render_template('resultado.html', imc=round(imc, 2))


if __name__ == '__main__':
    app.run(debug=True)