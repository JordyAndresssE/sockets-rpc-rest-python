# Comunicación entre Procesos en Python

Práctica de la materia de Sistemas Distribuidos. Implementa tres mecanismos de comunicación entre procesos: sockets TCP, llamadas a procedimientos remotos (XML-RPC) y una API REST.

## Componentes

| Archivo | Mecanismo | Descripción |
| --- | --- | --- |
| `servidor_chat.py` y `cliente_chat.py` | Sockets TCP e hilos | Chat en el puerto 55555 que reenvía cada mensaje a todos los clientes conectados. El cliente se desconecta con el mensaje `SALIR`. |
| `servidor_rpc.py` y `cliente_rpc.py` | XML-RPC | Servidor en el puerto 8000 que expone `calcular_imc` y `historial` para calcular el índice de masa corporal y consultar los cálculos anteriores. |
| `app.py` | API REST con FastAPI | CRUD de tareas en memoria con los endpoints `GET /tareas`, `GET /tareas/{id}`, `POST /tareas`, `PUT /tareas/{id}` y `DELETE /tareas/{id}`. |

## Tecnologías

- Python 3
- `socket`, `threading` y `xmlrpc` de la biblioteca estándar
- FastAPI y Pydantic

## Ejecución

Cada servidor se inicia en una terminal y su cliente en otra.

Chat por sockets:

```bash
python servidor_chat.py
python cliente_chat.py
```

Cálculo de IMC por XML-RPC:

```bash
python servidor_rpc.py
python cliente_rpc.py
```

API REST de tareas. Requiere instalar FastAPI y Uvicorn. El servidor XML-RPC también usa el puerto 8000, así que no ejecutes ambos a la vez con la configuración por defecto.

```bash
pip install fastapi uvicorn
uvicorn app:app --reload
```
