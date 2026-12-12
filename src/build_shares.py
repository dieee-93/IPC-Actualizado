"""Genera data/processed/engho2017_18_participaciones.csv: participación plutocrática nacional por nivel.

Columnas: nivel, codigo, descripcion, participacion_pct, n_registros, n_hogares (sin expandir).
n_hogares sirve como señal de precisión; el error de muestreo formal requiere las réplicas (NT4).
"""
from pathlib import Path
import pandas as pd
from engho import load_gastos, LEVELS

OUT = Path(__file__).resolve().parents[1] / "data" / "processed" / "engho2017_18_participaciones.csv"
ART = Path(__file__).resolve().parents[1] / "data" / "raw" / "engho2018_articulos.txt"


def main():
    g = load_gastos()
    a = pd.read_csv(ART, sep="|", dtype=str)
    desc = {"division": "division_desc", "grupo": "grupo_desc", "clase": "clase_desc",
            "subclase": "subclase_desc", "articulo": "articulo_desc"}
    tot = g["valor"].sum()
    out = []
    for lvl in LEVELS:
        agg = g.groupby(lvl).agg(valor=("valor", "sum"), n_registros=("valor", "size"), n_hogares=("id", "nunique"))
        names = a.drop_duplicates(lvl).set_index(lvl)[desc[lvl]].str.strip()
        agg["descripcion"] = names.reindex(agg.index)
        agg["participacion_pct"] = agg["valor"] / tot * 100
        agg = agg.reset_index().rename(columns={lvl: "codigo"})
        agg.insert(0, "nivel", lvl)
        out.append(agg[["nivel", "codigo", "descripcion", "participacion_pct", "n_registros", "n_hogares"]])
    df = pd.concat(out).round({"participacion_pct": 6})
    df.to_csv(OUT, index=False, encoding="utf-8")
    print(df.groupby("nivel").agg(categorias=("codigo", "size"), suma_pct=("participacion_pct", "sum")).round(3))


if __name__ == "__main__":
    main()
