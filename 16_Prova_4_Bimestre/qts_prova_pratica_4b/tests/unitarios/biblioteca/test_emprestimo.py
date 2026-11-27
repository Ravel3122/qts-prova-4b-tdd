import pytest
from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize("dias", [0, -1, -10])
def test_devolucao_em_dia_ou_atrasada(dias):
    multa = calcular_multa_atraso(dias) == 0.0

@pytest.mark.parametrize("dias, esperado", [
    (1, 1.5),
    (4, 6.0),
    (7, 10.5),
])
def test_atraso_leve(dias, esperado):
    assert calcular_multa_atraso(dias) == pytest.approx(esperado)

@pytest.mark.parametrize("dias, esperado", [
    (8, 29.0),
    (10, 35.0),])

def test_atraso_prolongado(dias, esperado):
    assert calcular_multa_atraso(dias) == pytest.approx(esperado)