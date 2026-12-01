"""API mínima para servir el modelo (actividad, parte opcional).

Ejecutar:  uvicorn api.main:app --reload --port 8000
Documentación interactiva en http://localhost:8000/docs
"""
from datetime import datetime

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Clasificador de falsas alarmas (formación)")
modelo = joblib.load("artefactos/modelo.joblib")


class Evento(BaseModel):
    provincia: str = Field(examples=["Madrid"])
    tipo_evento: str = Field(examples=["intrusion"])
    dispositivo: str = Field(examples=["detector_movimiento"])
    fecha_hora: datetime = Field(examples=["2026-11-20T23:15:00"])
    tiempo_resp_s: int = Field(gt=0, examples=[45])


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.post("/predecir")
def predecir(e: Evento):
    h = e.fecha_hora.hour
    X = pd.DataFrame([{
        "provincia": e.provincia, "tipo_evento": e.tipo_evento, "dispositivo": e.dispositivo,
        "hora": h, "noche": int(h < 7 or h >= 22), "fin_de_semana": int(e.fecha_hora.weekday() >= 5),
        "tiempo_resp_s": e.tiempo_resp_s,
    }])
    p = float(modelo.predict_proba(X)[0, 1])
    return {"prob_falsa_alarma": round(p, 3), "falsa_alarma": p >= 0.5}
