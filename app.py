from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DB_NAME = 'alumno.db'

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alumno (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        """)

@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    alumnos = conn.execute('SELECT * FROM alumno').fetchall()
    conn.close()
    return render_template('index.html', alumnos=alumnos)

@app.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute('INSERT INTO alumno (nombre, apellido, edad) VALUES (?, ?, ?)', (nombre, apellido, edad))
        return redirect('/')
    return render_template('create.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = sqlite3.connect(DB_NAME)
    alumno = conn.execute('SELECT * FROM alumno WHERE id = ?', (id,)).fetchone()
    conn.close()
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute('UPDATE alumno SET nombre = ?, apellido = ?, edad = ? WHERE id = ?', (nombre, apellido, edad, id))
        return redirect('/')
    return render_template('edit.html', alumno=alumno)

@app.route('/eliminar/<int:id>')
def eliminar(id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('DELETE FROM alumno WHERE id = ?', (id,))
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)