import socket 
import threading 
from datetime import datetime 

HOST = '127.0.0.1'
PORT = 55555

clientes = []

lock = threading.Lock() # LA IA nos ayuda explicandonos que 
#es necesario usar un Lock, para evitar errores cuando varios 
#hilos intenten modificar la lista clientes.

def registrar_mensaje(addr, mensaje):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  #USO DE IA: Usamos aqui para saber los parametros para tener un buen formato para la fecha y hora
    print(f"[{timestamp}] {addr[0]}:{addr[1]}: '{mensaje}'")


def enviar_a_todos(mensaje, cliente_emisor):
    with lock:  # IA nos ayuda explicando Lock que habiamos mencionado antes.
        for cliente in clientes:
            if cliente != cliente_emisor:
                try:
                    cliente.sendall(mensaje.encode('utf-8'))
                except:
                    clientes.remove(cliente)


def manejar_clientes(conn, addr):
    print(f"Cliente Conectado: {addr[0]}:{addr[1]}")
    
    with lock:
        clientes.append(conn)
    
    try:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            mensaje = data.decode('utf-8').strip()

            if mensaje.upper() == "SALIR":
                print(f"Cliente desconectado limpiamente: {addr[0]}:{addr[1]}")
                conn.sendall("Adios, te desconectaste del chat.".encode('utf-8'))
                break
            
            registrar_mensaje(addr, mensaje)

            mensaje_broadcast = f"{addr[0]}:{addr[1]} dice: {mensaje}"
            enviar_a_todos(mensaje_broadcast, conn)

    except ConnectionResetError:
        print(f"Cliente desconectado inesperadamente: {addr[0]}:{addr[1]}")

    finally:
        with lock:
            if conn in clientes:
                clientes.remove(conn)

        conn.close()

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor escuchando en {HOST}:{PORT}")
    print("Esperando conexiones...")

    while True:
        conn, addr = servidor.accept()
        thread = threading.Thread(target=manejar_clientes, args=(conn, addr))
        thread.daemon = True
        thread.start()


if __name__ == "__main__":
    iniciar_servidor()

