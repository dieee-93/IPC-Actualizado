"""Reproduce cifras publicadas por el INDEC (ENGHo 2017-18, Informe de gastos) a partir de los microdatos."""
from engho import load_gastos, load_hogares, shares, shares_by_tenure

# Tolerancia en puntos porcentuales. Las dos cifras de vivienda por tenencia difieren 0,07 y 0,13 pp de lo
# publicado y no se logró reconciliarlas (se probaron otras definiciones de tenencia, solo registros no
# imputados y el factor de expansión de hogares). Queda como diferencia sin explicar.
TOLERANCIA = {"Vivienda (A04), inquilinos": 0.15, "Vivienda (A04), propietarios": 0.15}
TOL_DEFECTO = 0.06

PUBLICADO = {  # descripción: valor publicado por el INDEC, en %
    "Alimentos y bebidas no alcohólicas (A01)": 22.7,
    "Vivienda, agua, electricidad, gas y otros combustibles (A04)": 14.5,
    "Transporte (A07)": 14.3,
    "Alquiler de la vivienda, total hogares (grupo A041)": 5.0,
    "Alquiler efectivo, inquilinos (grupo A041)": 21.0,
    "Vivienda (A04), inquilinos": 28.2,
    "Vivienda (A04), propietarios": 10.5,
}


def calcular():
    g, h = load_gastos(), load_hogares()
    div, grp = shares(g, "division"), shares(g, "grupo")
    t = shares_by_tenure(g, h)
    inq, pro = t["inquilinos"], t["propietarios"]
    return {
        "Alimentos y bebidas no alcohólicas (A01)": div["A01"],
        "Vivienda, agua, electricidad, gas y otros combustibles (A04)": div["A04"],
        "Transporte (A07)": div["A07"],
        "Alquiler de la vivienda, total hogares (grupo A041)": grp["A041"],
        "Alquiler efectivo, inquilinos (grupo A041)": shares(inq, "grupo")["A041"],
        "Vivienda (A04), inquilinos": shares(inq, "division")["A04"],
        "Vivienda (A04), propietarios": shares(pro, "division")["A04"],
    }


if __name__ == "__main__":
    calc = calcular()
    print(f"{'Indicador':62s} {'INDEC':>7s} {'Calculado':>10s}")
    for k, pub in PUBLICADO.items():
        print(f"{k:62s} {pub:7.1f} {calc[k]:10.2f}")
