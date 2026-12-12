"""Lectura y participaciones de gasto de la ENGHo 2017-2018 (microdatos INDEC).

Participación plutocrática de un nivel = sum(monto * pondera) del nivel / sum(monto * pondera) total.
`monto` ya viene mensualizado y `pondera` es el factor de expansión del hogar (ENGHo-MU).
Se incluyen todos los registros (imputados y no imputados), como en el Informe de gastos del INDEC.
"""
from pathlib import Path
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
LEVELS = ["division", "grupo", "clase", "subclase", "articulo"]
_STR = {c: str for c in LEVELS}


def load_gastos(raw=RAW):
    g = pd.read_csv(raw / "engho2018_gastos.txt", sep="|", dtype=_STR)
    g["valor"] = g["monto"] * g["pondera"]
    return g


def load_hogares(raw=RAW, cols=("id", "pondera", "regten")):
    return pd.read_csv(raw / "engho2018_hogares.txt", sep="|", usecols=list(cols))


def shares(g, level="division", mask=None):
    """Participación (%) de cada categoría en el gasto total de `g` (o de `g[mask]`)."""
    d = g if mask is None else g[mask]
    s = d.groupby(level)["valor"].sum()
    return (s / s.sum() * 100).rename("participacion_pct")


def shares_by_tenure(g, h):
    """Participación (%) de cada nivel entre inquilinos (regten=2) y propietarios (regten=1)."""
    m = g.merge(h[["id", "regten"]], on="id", how="left")
    return {k: m[m.regten == v] for k, v in (("propietarios", 1), ("inquilinos", 2))}
