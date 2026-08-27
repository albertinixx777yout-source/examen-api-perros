from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="API Perros - Examen Segunda Evaluacion")

class PerroBase(BaseModel):
    perro_nombre: str
    raza: str
    edad_perro: int
    propietario_id: int

class PerroResponse(PerroBase):
    perro_id: int

lista_perros = [
    {"perro_id": 1, "perro_nombre": "Max", "raza": "Labrador", "edad_perro": 3, "propietario_id": 101},
    {"perro_id": 2, "perro_nombre": "Bella", "raza": "Pug", "edad_perro": 2, "propietario_id": 102},
    {"perro_id": 3, "perro_nombre": "Rocky", "raza": "Pastor Alemán", "edad_perro": 4, "propietario_id": 103}
]

@app.get("/perros/", response_model=List[PerroResponse])
def obtener_perros():
    return lista_perros

@app.put("/perros/{perro_id}", response_model=PerroResponse)
def actualizar_perro(perro_id: int, perro_actualizado: PerroBase):
    for idx, perro in enumerate(lista_perros):
        if perro["perro_id"] == perro_id:
            perro_nuevo = perro_actualizado.dict()
            perro_nuevo["perro_id"] = perro_id
            lista_perros[idx] = perro_nuevo
            return perro_nuevo
    raise HTTPException(status_code=404, detail="Perro no encontrado")

@app.delete("/perros/{perro_id}")
def eliminar_perro(perro_id: int):
    for idx, perro in enumerate(lista_perros):
        if perro["perro_id"] == perro_id:
            perro_eliminado = lista_perros.pop(idx)
            return {"mensaje": f"Perro eliminado correctamente"}
    raise HTTPException(status_code=404, detail="Perro no encontrado")

