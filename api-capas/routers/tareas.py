from fastapi import APIRouter
from models import TareaEntrada, TareaSalida

router = APIRouter()

tarea_db = []
id_actual = 1

@router.post("/tareas", response_model=TareaSalida)
def crear_tarea(tarea: TareaEntrada):
    global id_actual
    nueva_tarea = TareaSalida(
        id = id_actual,
        titulo= tarea.titulo,
        descripcion=tarea.descripcion,
        completada = False
    )
    tarea_db.append(nueva_tarea)
    id_actual += 1
    return nueva_tarea
