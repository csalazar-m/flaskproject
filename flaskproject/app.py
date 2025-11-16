from flask import Flask
from flask import render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template("inicio.html")

@app.route('/ejercicio1',methods=['GET','POST'])
def ejercicio1():
    promedio = None
    estado = None

    if request.method == "POST":

        n1 = float(request.form["nota1"])
        n2 = float(request.form["nota2"])
        n3 = float(request.form["nota3"])

        asistencia = float(request.form["asistencia"])

        promedio = round((n1 + n2 + n3) / 3, 2)

        if promedio >= 40 and asistencia >= 75:
            estado = "Aprobado"
        else:
            estado = "Reprobado"

    return render_template("ejercicio1.html", promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET','POST'])
def ejercicio2():
    nombre_mayor = None
    cantidad_caracteres = None

    if request.method == "POST":
        n1 = request.form["nombre1"]
        n2 = request.form["nombre2"]
        n3 = request.form["nombre3"]

        nombres = [n1, n2, n3]

        # Nombre con más caracteres
        nombre_mayor = max(nombres, key=lambda x: len(x))
        cantidad_caracteres = len(nombre_mayor)

    return render_template(
        "ejercicio2.html",
        nombre_mayor=nombre_mayor,
        cantidad_caracteres=cantidad_caracteres
    )



if __name__ == '__main__':
             app.run(debug=True)

