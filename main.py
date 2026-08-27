from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="API Perros - Examen Segunda Evaluación")

# Modelo Pydantic para Perro
class PerroBase(BaseModel):
    perro_nombre: str
    raza: str
    edad_perro: int
    propietario_id: int

class PerroCreate(PerroBase):
    pass

class PerroResponse(PerroBase):
    perro_id: int

# Base de datos en memoria (diccionario)
db_perros = {}
current_id = 1

@app.post("/perros/", response_model=PerroResponse, status_code=201)
def crear_perro(perro: PerroCreate):
    global current_id
    nuevo_perro = perro.dict()
    nuevo_perro["perro_id"] = current_id
    db_perros[current_id] = nuevo_perro
    current_id += 1
    return nuevo_perro

@app.get("/perros/", response_model=List[PerroResponse])
def listar_perros():
    return list(db_perros.values())

@app.get("/perros/{perro_id}", response_model=PerroResponse)
def obtener_perro(perro_id: int):
    perro = db_perros.get(perro_id)
    if not perro:
        raise HTTPException(status_code=404, detail="Perro no encontrado")
    return perro

@app.put("/perros/{perro_id}", response_model=PerroResponse)
def actualizar_perro(perro_id: int, perro_actualizado: PerroCreate):
    if perro_id not in db_perros:
        raise HTTPException(status_code=404, detail="Perro no encontrado")
    perro = perro_actualizado.dict()
    perro["perro_id"] = perro_id
    db_perros[perro_id] = perro
    return perro

@app.delete("/perros/{perro_id}")
def eliminar_perro(perro_id: int):
    if perro_id not in db_perros:
        raise HTTPException(status_code=404, detail="Perro no encontrado")
    del db_perros[perro_id]
    return {"mensaje": "Perro eliminado correctamente"}

