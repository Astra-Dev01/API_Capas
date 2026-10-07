from fastapi import FastAPI
from routers import tareas

app = FastAPI(title="API de tareas/Todo-List")

app.include_router(tareas.router)

@app.get("/")
def root():
    return {"mensaje": "Bienvenid@ al API de tareas Todo-List"}