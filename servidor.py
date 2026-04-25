from fastapi import FastAPI
import pickle
import os
import numpy as np

app = FastAPI()
archivo_cerebro = "cerebro_dino.pkl"

def cargar_tabla():
    if os.path.exists(archivo_cerebro):
        try:
            with open(archivo_cerebro, 'rb') as f:
                return pickle.load(f)
        except:
            return {}
    return {}

q_table = cargar_tabla()

@app.get("/decidir")
async def decidir(dx_c: int, dy_c: int, dx_v: int, dy_v: int):
    estado = (dx_c, dy_c, dx_v, dy_v)
    if estado in q_table:
        accion = int(np.argmax(q_table[estado]))
    else:
        accion = int(np.random.randint(0, 5)) 
    return {"accion": accion}

@app.get("/status")
async def status():
    return {"estados_conocidos": len(q_table)}

