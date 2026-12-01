"""Carga, limpieza y preparación de variables. Datos sintéticos de formación."""
import pandas as pd

COLUMNAS = ["id_evento", "fecha_hora", "provincia", "tipo_evento",
            "dispositivo", "tiempo_resp_s", "falsa_alarma"]
CATEGORICAS = ["provincia", "tipo_evento", "dispositivo"]


def cargar(ruta: str = "data/eventos_alarma.csv") -> pd.DataFrame:
    return pd.read_csv(ruta, parse_dates=["fecha_hora"])


def limpiar(df: pd.DataFrame) -> pd.DataFrame:
    """Quita duplicados, filas sin columnas clave y tiempos de respuesta imposibles."""
    faltan = set(COLUMNAS) - set(df.columns)
    if faltan:
        raise ValueError(f"Faltan columnas: {sorted(faltan)}")
    df = df.drop_duplicates("id_evento")
    df = df.dropna(subset=["fecha_hora", "tipo_evento", "falsa_alarma"])
    df = df[(df["tiempo_resp_s"] > 0) & (df["tiempo_resp_s"] < 3600)]
    return df.reset_index(drop=True)


def variables(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Variables de entrada (X) y objetivo (y: es falsa alarma)."""
    X = df[CATEGORICAS].copy()
    X["hora"] = df["fecha_hora"].dt.hour
    X["noche"] = ((X["hora"] < 7) | (X["hora"] >= 22)).astype(int)
    X["fin_de_semana"] = (df["fecha_hora"].dt.dayofweek >= 5).astype(int)
    X["tiempo_resp_s"] = df["tiempo_resp_s"]
    y = df["falsa_alarma"].astype(int)
    return X, y
