from flask import Flask, request, redirect, url_for, flash, render_template

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Necesaria para usar flash messages

@app.route('/login', methods=['POST'])
def login():
    # Obtenemos los datos del formulario (por su atributo 'name')
    username = request.form['username']
    password = request.form['password']

    # --- Aquí va tu lógica de autenticación -->
    # (Por ahora, solo comprobamos un usuario simple)
    if username == 'admin' and password == '1234':
        flash('¡Inicio de sesión exitoso!', 'success')
        # Rediriges a una página de bienvenida (que tendrías que crear)
        return redirect(url_for('home'))
    else:
        flash('Usuario o contraseña incorrectos', 'danger')
        # Regresa al usuario a la página de login
        return redirect(url_for('login_page'))  # Deberías tener una ruta para la página de login

# Necesitas definir estas rutas también:
@app.route('/')
def login_page():
    return render_template('login.html')  # Tu template de login

@app.route('/home')
def home():
    return 'Página de inicio - Bienvenido'

if __name__ == '__main__':
    app.run(debug=True)