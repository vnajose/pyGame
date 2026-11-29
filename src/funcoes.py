"""Regras da cobra no jogo Bolha: movimento, colisões, pontos, vidas, porta e vitória.

Todas as funções são puras: recebem dados, devolvem um resultado e não usam Pygame.
Posições são tuplas (coluna, linha) e o mapa é uma lista de listas de caracteres.
"""

from src.config import (
    PONTOS_POR_COMIDA,
    BONUS_PONTOS,
    CARACTERE_PAREDE,
    CARACTERE_PORTA,
)


# ---------------- Movimento ----------------

def criar_cobra_inicial(inicio, tamanho):
    """Cria a cobra com a cabeça no início e o corpo estendido para a esquerda."""
    coluna, linha = inicio
    cobra = []
    for indice in range(tamanho):
        cobra.append((coluna - indice, linha))
    return cobra


def eh_direcao_oposta(direcao_1, direcao_2):
    """Verdadeiro se as duas direções forem opostas (ex.: direita e esquerda)."""
    return direcao_1[0] == -direcao_2[0] and direcao_1[1] == -direcao_2[1]


def proxima_posicao(cabeca, direcao):
    """Devolve a nova posição da cabeça andando uma casa na direção."""
    return (cabeca[0] + direcao[0], cabeca[1] + direcao[1])


def mover_cobra(cobra, nova_cabeca, comeu):
    """Devolve uma cobra nova com a cabeça na frente.

    Se comeu, a cauda fica e a cobra cresce uma casa. A lista original não é alterada.
    """
    nova_cobra = [nova_cabeca] + list(cobra)
    if not comeu:
        nova_cobra.pop()
    return nova_cobra


# ---------------- Colisões ----------------

def fora_do_mapa(posicao, mapa):
    """Verdadeiro se a posição estiver fora da matriz do mapa."""
    coluna, linha = posicao
    return linha < 0 or linha >= len(mapa) or coluna < 0 or coluna >= len(mapa[0])


def bateu_na_parede(posicao, mapa):
    """Verdadeiro se a posição for parede ou estiver fora do mapa."""
    if fora_do_mapa(posicao, mapa):
        return True
    coluna, linha = posicao
    return mapa[linha][coluna] == CARACTERE_PAREDE


def bateu_na_porta(posicao, mapa):
    """Verdadeiro se a posição for a porta da fase (caractere P).

    A função só diz se a cobra chegou na porta. Quem decide se a porta está
    aberta ou fechada é porta_aberta(), no recomendacao.py.
    """
    if fora_do_mapa(posicao, mapa):
        return False
    coluna, linha = posicao
    return mapa[linha][coluna] == CARACTERE_PORTA


def bateu_no_corpo(posicao, cobra):
    """Verdadeiro se a posição estiver em alguma parte da cobra."""
    return posicao in cobra


def encontrar_comida(posicao, comidas):
    """Devolve a comida que está na posição, ou None se não houver nenhuma."""
    for comida in comidas:
        if comida["posicao"] == posicao:
            return comida
    return None


# ---------------- Pontos, vidas e vitória ----------------

def calcular_pontos(pontos_atual, pontos_ganhos):
    """Soma os pontos ganhos à pontuação atual."""
    return pontos_atual + pontos_ganhos


def calcular_pontos_comida(fora_da_bolha):
    """Pontos de uma comida: 10, ou 15 se for a comida "fora da bolha"."""
    if fora_da_bolha:
        return PONTOS_POR_COMIDA + BONUS_PONTOS
    return PONTOS_POR_COMIDA


def tomar_dano(vida_atual, dano):
    """Reduz a vida atual com base no dano recebido."""
    return vida_atual - dano


def jogador_perdeu(vidas):
    """Indica se o jogador ficou sem vidas."""
    return vidas <= 0


def venceu(fase_atual, total_fases):
    """Verdadeiro se a fase que o jogador acabou de passar for a última.

    `fase_atual` começa em 1. Chamada quando a cobra passa pela porta aberta:
    se for a última fase, é vitória; senão, o jogo vai para a próxima fase.
    """
    return fase_atual >= total_fases