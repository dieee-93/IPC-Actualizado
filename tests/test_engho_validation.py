import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "engho2018_gastos.txt"
pytestmark = pytest.mark.skipif(not RAW.exists(), reason="Faltan los microdatos de la ENGHo en data/raw")


def test_reproduce_cifras_publicadas_por_indec():
    from validate_engho import calcular, PUBLICADO, TOLERANCIA, TOL_DEFECTO
    calc = calcular()
    for k, pub in PUBLICADO.items():
        assert abs(calc[k] - pub) <= TOLERANCIA.get(k, TOL_DEFECTO), f"{k}: INDEC {pub} vs calculado {calc[k]:.3f}"


def test_cantidad_de_registros_y_hogares():
    from engho import load_gastos, load_hogares
    g, h = load_gastos(), load_hogares()
    assert len(g) == 901804
    assert len(h) == 21547
    assert round(h["pondera"].sum()) == 12642525
