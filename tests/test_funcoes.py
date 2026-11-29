"""Testes das regras da cobra (src/funcoes.py)."""

from src.config import PONTOS_POR_COMIDA, BONUS_PONTOS
from src.funcoes import (
    criar_cobra_inicial,
    eh_direcao_oposta,
    proxima_posicao,
    mover_cobra,
    bateu_na_parede,
    bateu_na_porta,
    bateu_no_corpo,
    encontrar_comida,
    calcular_pontos,
    calcular_pontos_comida,
    tomar_dano,
    jogador_perdeu,
    venceu,
)

MAPA = [
    list("#####"),
    list("#...#"),
    list("#..P#"),
    list("#####"),
]


# --- Movimento -------------------------------------------------------

def test_cobra_inicial_tem_tamanho_pedido_e_cabeca_no_inicio():
    """A cabeça fica no início e o corpo se estende para a esquerda."""
    assert criar_cobra_inicial((5, 3), 3) == [(5, 3), (4, 3), (3, 3)]


def test_direcoes_opostas():
    """Direita e esquerda, cima e baixo são opostas."""
    assert eh_direcao_oposta((1, 0), (-1, 0)) is True
    assert eh_direcao_oposta((0, -1), (0, 1)) is True


def test_direcoes_que_nao_sao_opostas():
    """Direções iguais ou perpendiculares não são opostas."""
    assert eh_direcao_oposta((1, 0), (1, 0)) is False
    assert eh_direcao_oposta((1, 0), (0, 1)) is False


def test_proxima_posicao_nas_quatro_direcoes():
    """A cabeça anda exatamente uma casa na direção."""
    assert proxima_posicao((2, 2), (1, 0)) == (3, 2)
    assert proxima_posicao((2, 2), (-1, 0)) == (1, 2)
    assert proxima_posicao((2, 2), (0, -1)) == (2, 1)
    assert proxima_posicao((2, 2), (0, 1)) == (2, 3)


def test_mover_sem_comer_mantem_tamanho():
    """Sem comida, a cabeça avança e a cauda sai."""
    cobra = [(3, 1), (2, 1), (1, 1)]
    assert mover_cobra(cobra, (4, 1), False) == [(4, 1), (3, 1), (2, 1)]


def test_mover_comendo_cresce():
    """Com comida, a cauda fica e a cobra cresce uma casa."""
    cobra = [(3, 1), (2, 1), (1, 1)]
    assert mover_cobra(cobra, (4, 1), True) == [(4, 1), (3, 1), (2, 1), (1, 1)]


def test_mover_nao_altera_lista_original():
    """A função devolve uma lista nova, sem mexer na cobra recebida."""
    cobra = [(3, 1), (2, 1)]
    mover_cobra(cobra, (4, 1), False)
    assert cobra == [(3, 1), (2, 1)]


# --- Colisões --------------------------------------------------------

def test_bateu_na_parede():
    """O caractere # é parede."""
    assert bateu_na_parede((0, 1), MAPA) is True


def test_casa_livre_nao_e_parede():
    """O caractere . é livre."""
    assert bateu_na_parede((2, 2), MAPA) is False


def test_fora_do_mapa_conta_como_parede():
    """Posições fora da matriz contam como parede."""
    assert bateu_na_parede((-1, 1), MAPA) is True
    assert bateu_na_parede((2, 10), MAPA) is True


def test_porta_nao_e_parede():
    """A porta tem regra própria: bateu_na_parede não a trata como parede."""
    assert bateu_na_parede((3, 2), MAPA) is False


def test_bateu_na_porta():
    """O caractere P é a porta."""
    assert bateu_na_porta((3, 2), MAPA) is True


def test_casa_livre_e_parede_nao_sao_porta():
    """Casas livres e paredes não são porta."""
    assert bateu_na_porta((1, 1), MAPA) is False
    assert bateu_na_porta((0, 0), MAPA) is False


def test_fora_do_mapa_nao_e_porta():
    """Fora do mapa não dá erro e não conta como porta."""
    assert bateu_na_porta((-1, 2), MAPA) is False
    assert bateu_na_porta((3, 10), MAPA) is False


def test_bateu_no_corpo():
    """Posição ocupada pela cobra é colisão; posição vazia não."""
    cobra = [(3, 1), (2, 1), (1, 1)]
    assert bateu_no_corpo((2, 1), cobra) is True
    assert bateu_no_corpo((3, 2), cobra) is False


def test_encontrar_comida():
    """Devolve a comida da posição, ou None se não houver."""
    comidas = [
        {"categoria": "Games", "posicao": (1, 1), "fora_da_bolha": False},
        {"categoria": "Música", "posicao": (2, 1), "fora_da_bolha": True},
    ]
    assert encontrar_comida((2, 1), comidas) == comidas[1]
    assert encontrar_comida((3, 3), comidas) is None


# --- Pontos, vidas e vitória -----------------------------------------

def test_calcular_pontos():
    """Soma os pontos ganhos aos atuais."""
    assert calcular_pontos(10, 5) == 15


def test_pontos_de_comida_comum():
    """Comida comum vale os pontos normais."""
    assert calcular_pontos_comida(False) == PONTOS_POR_COMIDA


def test_pontos_de_comida_fora_da_bolha():
    """Comida fora da bolha vale os pontos normais mais o bônus."""
    assert calcular_pontos_comida(True) == PONTOS_POR_COMIDA + BONUS_PONTOS


def test_tomar_dano():
    """O dano é descontado da vida."""
    assert tomar_dano(3, 1) == 2


def test_jogador_perdeu():
    """Perde com zero vidas (ou menos) e não perde com vidas sobrando."""
    assert jogador_perdeu(0) is True
    assert jogador_perdeu(-1) is True
    assert jogador_perdeu(1) is False


def test_nao_venceu_antes_da_ultima_fase():
    """Passar pela porta da fase 1 de 2 leva à fase 2, não à vitória."""
    assert venceu(1, 2) is False


def test_venceu_na_ultima_fase():
    """Passar pela porta da última fase é vitória."""
    assert venceu(2, 2) is True


def test_jogo_de_uma_fase_vence_na_primeira_porta():
    """Com uma fase só, a primeira porta já é a vitória."""
    assert venceu(1, 1) is True