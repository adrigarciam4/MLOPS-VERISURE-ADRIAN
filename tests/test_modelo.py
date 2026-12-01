"""Puerta de calidad: el modelo no avanza si no supera el umbral."""
import json
import os
from pathlib import Path

import pytest

UMBRAL_F1 = float(os.getenv("UMBRAL_F1", "0.65"))
METRICAS = Path("artefactos/metricas.json")


@pytest.mark.skipif(not METRICAS.exists(), reason="Primero entrena: python -m src.entrenar")
def test_f1_supera_umbral():
    f1 = json.loads(METRICAS.read_text())["f1"]
    assert f1 >= UMBRAL_F1, f"F1 {f1:.3f} por debajo del umbral {UMBRAL_F1}"
