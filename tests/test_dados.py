from pathlib import Path

import pytest

from src.config import COLUNAS, LINHAS
from src.dados import carregar_mapa, encontrar_porta


PASTA_PROJETO = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("nome_fase", ["fase1.txt", "fase2.txt"])
def test_carrega_mapas_com_dimensoes_e_pontos_validos(nome_fase):
    mapa = carregar_mapa(PASTA_PROJETO / "data" / nome_fase)

    assert len(mapa) == LINHAS
    assert all(len(linha) == COLUNAS for linha in mapa)
    assert sum(linha.count("S") for linha in mapa) == 1
    assert sum(linha.count("P") for linha in mapa) == 1


@pytest.mark.parametrize("nome_fase", ["fase1.txt", "fase2.txt"])
def test_encontra_porta_das_fases(nome_fase):
    mapa = carregar_mapa(PASTA_PROJETO / "data" / nome_fase)

    assert encontrar_porta(mapa) == (39, 13)


def test_encontrar_porta_sem_porta_gera_erro():
    with pytest.raises(ValueError, match="porta"):
        encontrar_porta([list("..."), list(".#.")])
