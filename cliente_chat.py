import socket
import threading

HOST = "127.0.0.1"
PORT = 55555


def recibir_mensajes(cliente):
    while True:
        try:
            mensaje = cliente.recv(1024).decode("utf-8")

            if not mensaje:
                break

            print(f"\n{mensaje}")
            print("Tú: ", end="", flush=True)

        except:
            break


def iniciar_cliente():
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PORT))

    print("Conectado al chat.")
    print("Escribe tus mensajes. Para salir escribe SALIR.")

    hilo_recibir = threading.Thread(target=recibir_mensajes, args=(cliente,))
    hilo_recibir.daemon = True
    hilo_recibir.start()

    while True:
        mensaje = input("Tú: ")

        cliente.sendall(mensaje.encode("utf-8"))

        if mensaje.upper() == "SALIR":
            break

    cliente.close()
    print("Cliente cerrado.")


if __name__ == "__main__":
    iniciar_cliente()