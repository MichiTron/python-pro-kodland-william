# Importar
from flask import Flask, render_template


app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variables que permiten calcular el consumo energético de los aparatos
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    return size * home_coef + lights * light_coef + device * devices_coef 

# La primera página
@app.route('/')
def index():
    return render_template('index.html')

# La segunda página
# int: evita inyectar texto en los enlaces de las plantillas
# max: un número gigante en la URL responde 404 en vez de fallar
@app.route('/<int(max=1000):size>')
def lights(size):
    return render_template(
                            'lights.html', 
                            size=str(size)
                           )

# La tercera página
@app.route('/<int(max=1000):size>/<int(max=1000):lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',
                            size = str(size), 
                            lights = str(lights)                           
                           )

# Cálculo
@app.route('/<int(max=1000):size>/<int(max=1000):lights>'
           '/<int(max=1000):device>')
def end(size, lights, device):
    return render_template('end.html', 
                            result=result_calculate(size,
                                                    lights, 
                                                    device
                                                    )
                        )
if __name__ == "__main__":
    app.run(debug=True)
