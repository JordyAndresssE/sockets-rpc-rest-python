import xmlrpc.client

servidor = xmlrpc.client.ServerProxy("http://127.0.0.1:8000/", allow_none=True)


def mostrar_resultado(resultado):
    if resultado["error"]:
        print("ERROR:", resultado["mensaje"])
    else:
        print("Resultado correcto:")
        print(f"Peso: {resultado['peso_kg']} kg")
        print(f"Altura: {resultado['altura_m']} m")
        print(f"IMC: {resultado['imc']}")
        print(f"Categoría: {resultado['categoria']}")
        print(f"Fecha: {resultado['fecha']}")


print("=== PRUEBAS DE CALCULO DE IMC CON RPC ===\n")

print("Prueba 1: Datos normales")
resultado1 = servidor.calcular_imc(70, 1.75)
mostrar_resultado(resultado1)

print("\nPrueba 2: Sobrepeso")
resultado2 = servidor.calcular_imc(85, 1.70)
mostrar_resultado(resultado2)

print("\nPrueba 3: Error con peso negativo")
resultado3 = servidor.calcular_imc(-60, 1.65)
mostrar_resultado(resultado3)

print("\nPrueba 4: Error con altura cero")
resultado4 = servidor.calcular_imc(60, 0)
mostrar_resultado(resultado4)

print("\nPrueba 5: Otro cálculo correcto")
resultado5 = servidor.calcular_imc(50, 1.60)
mostrar_resultado(resultado5)

print("\n=== HISTORIAL DE ULTIMOS 5 CALCULOS CORRECTOS ===")
historial = servidor.historial()

for i, item in enumerate(historial, start=1):
    print(f"{i}. {item['fecha']} | IMC: {item['imc']} | Categoría: {item['categoria']}")