
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    error = None

    if request.method == 'POST':
        try:
            nombre = request.form['nombre'].strip()
            edad = int(request.form['edad'])
            cantidad = int(request.form['cantidad'])

            if not nombre or edad < 0 or cantidad < 1:
                error = 'Ingresa datos válidos en todos los campos.'
            else:
                precio_tarro = 9000
                total_sin_descuento = cantidad * precio_tarro

                if edad < 18:
                    porcentaje = 0
                elif edad <= 30:
                    porcentaje = 15
                else:
                    porcentaje = 25

                descuento = total_sin_descuento * porcentaje / 100
                total_final = total_sin_descuento - descuento

                resultado = {
                    'nombre': nombre,
                    'total_sin_descuento': int(total_sin_descuento),
                    'porcentaje': porcentaje,
                    'descuento': int(descuento),
                    'total_final': int(total_final)
                }

        except (ValueError, KeyError):
            error = 'Revisa los datos ingresados.'

    return render_template(
        'ejercicio1.html',
        resultado=resultado,
        error=error
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ''

    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        contrasena = request.form.get('contrasena', '')

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido administrador juan'

        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido usuario pepe'

        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template(
        'ejercicio2.html',
        mensaje=mensaje
    )


if __name__ == '__main__':
    app.run(debug=True)
