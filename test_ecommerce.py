import pytest
from ecommerce import calcular_preco_final 


def test_preco_sem_cupom():
    assert calcular_preco_final(100) == 120


def test_preco_com_promo10():
    assert calcular_preco_final(100, cupom="PROMO10") == pytest.approx(110)


def test_preco_com_promo20():
    assert calcular_preco_final(200, cupom="PROMO20") == pytest.approx(180)


def test_cupom_invalido():
    assert calcular_preco_final(100, cupom="INVALIDO") == 120


def test_preco_invalido():
    with pytest.raises(ValueError):
        calcular_preco_final(0)


def test_frete_gratis_parametro():
    assert calcular_preco_final(100, frete_gratis=True) == 100


def test_frete_gratis_por_valor():
    assert calcular_preco_final(600) == 600


def test_valor_limite_500():
    # 500 não deve ser frete grátis 
    assert calcular_preco_final(500) == 520