from xmlrpc.server import SimpleXMLRPCServer
from datetime import datetime

HOST = "127.0.0.1"
PORT = 8000

historial_calculos = []


def obtener_categoria(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"


def calcular_imc(peso_kg, altura_m):
    if peso_kg <= 0 or altura_m <= 0:
        return {
            "error": True,
            "mensaje": "El peso y la altura deben ser valores positivos mayores que cero."
        }

    imc = peso_kg / (altura_m ** 2)
    imc_redondeado = round(imc, 2)
    categoria = obtener_categoria(imc_redondeado)

    resultado = {
        "error": False,
        "peso_kg": peso_kg,
        "altura_m": altura_m,
        "imc": imc_redondeado,
        "categoria": categoria,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    historial_calculos.append(resultado)

    if len(historial_calculos) > 5:
        historial_calculos.pop(0)

    return resultado


def historial():
    return historial_calculos


servidor = SimpleXMLRPCServer((HOST, PORT), allow_none=True)
servidor.register_function(calcular_imc, "calcular_imc")
servidor.register_function(historial, "historial")

print(f"Servidor RPC escuchando en http://{HOST}:{PORT}")
print("Funciones disponibles: calcular_imc(peso_kg, altura_m), historial()")
servidor.serve_forever()