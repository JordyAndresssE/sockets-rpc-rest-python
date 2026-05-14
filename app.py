from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API REST de Tareas")

tareas = {}
contador_id = 1


class TareaCrear(BaseModel):
    titulo: str
    descripcion: str


@app.get("/")
def inicio():
    return {"mensaje": "API REST de tareas funcionando correctamente"}


@app.get("/tareas")
def listar_tareas():
    return {
        "total": len(tareas),
        "tareas": list(tareas.values())
    }


@app.get("/tareas/{id}")
def obtener_tarea(id: int):
    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail={"mensaje": "La tarea solicitada no existe"}
        )

    return tareas[id]


@app.post("/tareas")
def crear_tarea(tarea: TareaCrear):
    global contador_id

    if tarea.titulo.strip() == "" or tarea.descripcion.strip() == "":
        raise HTTPException(
            status_code=400,
            detail={"mensaje": "El título y la descripción no pueden estar vacíos"}
        )

    nueva_tarea = {
        "id": contador_id,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "estado": "pendiente"
    }

    tareas[contador_id] = nueva_tarea
    contador_id += 1

    return {
        "mensaje": "Tarea creada correctamente",
        "tarea": nueva_tarea
    }


@app.put("/tareas/{id}")
def completar_tarea(id: int):
    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail={"mensaje": "No se puede completar porque la tarea no existe"}
        )

    tareas[id]["estado"] = "completada"

    return {
        "mensaje": "Tarea marcada como completada",
        "tarea": tareas[id]
    }


@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail={"mensaje": "No se puede eliminar porque la tarea no existe"}
        )

    tarea_eliminada = tareas.pop(id)

    return {
        "mensaje": "Tarea eliminada correctamente",
        "tarea_eliminada": tarea_eliminada
    }