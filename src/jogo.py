"""Loop principal do jogo Bolha: janela, estados, controles, fases e integração."""

import pygame

from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    TITULO_JOGO,
    VIDAS_INICIAIS,
    TAMANHO_INICIAL_COBRA,
    CATEGORIAS,
    CAMINHO_RECORDE,
    CAMINHOS_FASES,
    DIVERSIDADE_PORTA,
    PONTOS_POR_COMIDA,
    BONUS_PONTOS,
    COR_FUNDO,
    COR_TEXTO,
)
from src.dados import (
    carregar_recorde,
    salvar_recorde,
    carregar_mapa,
    encontrar_inicio,
    encontrar_porta,
    listar_celulas_livres,
)
from src.recomendacao import (
    criar_pesos_iniciais,
    reforcar_categoria,
    gerar_comidas,
    calcular_diversidade,
    intervalo_por_diversidade,
    porta_aberta,
    categoria_favorita,
    porcentagem_categoria,
)
from src.desenho import (
    desenhar_mapa,
    desenhar_cobra,
    desenhar_comidas,
    desenhar_painel,
    desenhar_porta,
)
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

# O gráfico do feed é opcional ("se der tempo"). Se ainda não existir no
# desenho.py, a tela final mostra a lista em texto no lugar dele.
try:
    from src.desenho import desenhar_grafico_feed
except ImportError:
    desenhar_grafico_feed = None

# Estados do jogo
INICIO = "inicio"
JOGANDO = "jogando"
PAUSA = "pausa"
FIM = "fim"
VITORIA = "vitoria"

# Direções: (deslocamento na coluna, deslocamento na linha)
CIMA = (0, -1)
BAIXO = (0, 1)
ESQUERDA = (-1, 0)
DIREITA = (1, 0)

TECLAS_DIRECAO = {
    pygame.K_UP: CIMA,
    pygame.K_w: CIMA,
    pygame.K_DOWN: BAIXO,
    pygame.K_s: BAIXO,
    pygame.K_LEFT: ESQUERDA,
    pygame.K_a: ESQUERDA,
    pygame.K_RIGHT: DIREITA,
    pygame.K_d: DIREITA,
}

DANO_POR_BATIDA = 1

REGRAS = [
    "Coma conteúdos (comidas). Cada um vale " + str(PONTOS_POR_COMIDA) + " pontos.",
    "O algoritmo aprende: quanto mais você come uma categoria, mais ela aparece.",
    "A comida de contorno branco está fora da bolha: vale +" + str(BONUS_PONTOS) + " pontos.",
    "Diversidade baixa deixa a cobra mais rápida (modo vício).",
    "A porta só abre com diversidade " + str(DIVERSIDADE_PORTA) + "% ou mais.",
    "Porta fechada, parede ou o próprio corpo tiram uma vida.",
    "Passe pela porta aberta para ir à próxima fase.",
    "Passe pela porta da última fase para vencer!",
]


def carregar_fases():
    """Lê todos os mapas da lista CAMINHOS_FASES, na ordem."""
    mapas = []
    for caminho in CAMINHOS_FASES:
        mapas.append(carregar_mapa(caminho))
    return mapas


def mapa_atual(partida, mapas):
    """Devolve o mapa da fase em que o jogador está (a fase começa em 1)."""
    return mapas[partida["fase"] - 1]


def colocar_cobra_no_inicio(partida, mapa):
    """Põe a cobra no S do mapa, com tamanho inicial, e gera comidas novas."""
    partida["cobra"] = criar_cobra_inicial(encontrar_inicio(mapa), TAMANHO_INICIAL_COBRA)
    partida["direcao"] = DIREITA
    partida["proxima_direcao"] = DIREITA
    partida["comidas"] = gerar_comidas(
        partida["pesos"], listar_celulas_livres(mapa), partida["cobra"]
    )


def nova_partida(mapas):
    """Cria o dicionário com todo o estado de uma partida nova, na fase 1."""
    partida = {
        "fase": 1,
        "pesos": criar_pesos_iniciais(CATEGORIAS),
        "historico": [],
        "pontos": 0,
        "vidas": VIDAS_INICIAIS,
        "tempo_acumulado": 0,
    }
    colocar_cobra_no_inicio(partida, mapas[0])
    return partida


def perder_vida(partida, mapa):
    """Tira uma vida e recomeça a cobra no S da fase atual (pontos e feed mantidos)."""
    partida["vidas"] = tomar_dano(partida["vidas"], DANO_POR_BATIDA)
    colocar_cobra_no_inicio(partida, mapa)


def passar_pela_porta(partida, mapas):
    """A cobra entrou na porta aberta: vai para a próxima fase ou vence o jogo.

    Pontos, vidas e o feed (pesos e histórico) continuam de uma fase para a outra:
    a bolha vai junto com o jogador.
    """
    if venceu(partida["fase"], len(mapas)):
        return VITORIA

    partida["fase"] = partida["fase"] + 1
    colocar_cobra_no_inicio(partida, mapa_atual(partida, mapas))
    return JOGANDO


def dar_um_passo(partida, mapas):
    """Anda a cobra uma casa e aplica porta, colisões e comida. Devolve o novo estado."""
    mapa = mapa_atual(partida, mapas)
    partida["direcao"] = partida["proxima_direcao"]
    cobra = partida["cobra"]
    nova_cabeca = proxima_posicao(cobra[0], partida["direcao"])

    # Porta: aberta leva adiante; fechada funciona como parede.
    if bateu_na_porta(nova_cabeca, mapa):
        diversidade = calcular_diversidade(partida["historico"])
        if porta_aberta(diversidade):
            return passar_pela_porta(partida, mapas)
        perder_vida(partida, mapa)
        return FIM if jogador_perdeu(partida["vidas"]) else JOGANDO

    # A cauda vai sair do lugar neste passo, então não conta como colisão.
    corpo_sem_cauda = cobra[:-1]
    if bateu_na_parede(nova_cabeca, mapa) or bateu_no_corpo(nova_cabeca, corpo_sem_cauda):
        perder_vida(partida, mapa)
        return FIM if jogador_perdeu(partida["vidas"]) else JOGANDO

    comida = encontrar_comida(nova_cabeca, partida["comidas"])
    comeu = comida is not None
    partida["cobra"] = mover_cobra(cobra, nova_cabeca, comeu)

    if comeu:
        partida["pontos"] = calcular_pontos(
            partida["pontos"], calcular_pontos_comida(comida["fora_da_bolha"])
        )
        partida["pesos"], partida["historico"] = reforcar_categoria(
            partida["pesos"], partida["historico"], comida["categoria"]
        )
        partida["comidas"] = gerar_comidas(
            partida["pesos"], listar_celulas_livres(mapa), partida["cobra"]
        )

    return JOGANDO


# ---------------- Telas ----------------

def desenhar_texto_centralizado(tela, fonte, texto, y):
    """Escreve um texto centralizado na horizontal."""
    superficie = fonte.render(texto, True, COR_TEXTO)
    tela.blit(superficie, superficie.get_rect(center=(LARGURA_TELA // 2, y)))


def desenhar_tela_inicio(tela, fonte_grande, fonte):
    """Tela inicial com o título, as regras e os controles."""
    tela.fill(COR_FUNDO)
    desenhar_texto_centralizado(tela, fonte_grande, TITULO_JOGO, 70)

    y = 150
    for regra in REGRAS:
        desenhar_texto_centralizado(tela, fonte, regra, y)
        y = y + 34

    desenhar_texto_centralizado(tela, fonte, "Setas/WASD movem  |  P pausa  |  ESC sai", y + 30)
    desenhar_texto_centralizado(tela, fonte, "Enter para começar", y + 70)


def desenhar_feed(tela, fonte, historico):
    """Mostra o feed na tela final: o gráfico do Yudy ou, sem ele, a lista em texto."""
    if desenhar_grafico_feed is not None:
        desenhar_grafico_feed(tela, fonte, historico)
        return

    desenhar_texto_centralizado(tela, fonte, "Seu feed:", 200)
    y = 240
    for categoria in CATEGORIAS:
        desenhar_texto_centralizado(tela, fonte, f"{categoria}: {historico.count(categoria)}", y)
        y = y + 30


def desenhar_tela_final(tela, fonte_grande, fonte, titulo, partida, recorde):
    """Tela de fim de jogo ou de vitória, com a pontuação e o feed."""
    tela.fill(COR_FUNDO)
    desenhar_texto_centralizado(tela, fonte_grande, titulo, 80)
    desenhar_texto_centralizado(
        tela, fonte, f"Pontuação: {partida['pontos']}    Recorde: {recorde}", 140
    )
    desenhar_feed(tela, fonte, partida["historico"])
    desenhar_texto_centralizado(tela, fonte, "Enter para jogar de novo", ALTURA_TELA - 40)


def desenhar_jogo(tela, fonte, partida, mapas):
    """Desenha o mapa, a porta, as comidas, a cobra e o painel."""
    mapa = mapa_atual(partida, mapas)
    diversidade = calcular_diversidade(partida["historico"])
    favorita = categoria_favorita(partida["pesos"])

    desenhar_mapa(tela, mapa)
    desenhar_porta(tela, encontrar_porta(mapa), porta_aberta(diversidade))
    desenhar_comidas(tela, partida["comidas"], fonte)
    desenhar_cobra(tela, partida["cobra"])
    desenhar_painel(
        tela, fonte, partida["pontos"], partida["vidas"], diversidade,
        favorita, porcentagem_categoria(partida["pesos"], favorita),
        partida["fase"],
    )


# ---------------- Loop principal ----------------

def executar_jogo():
    """Executa o loop principal: eventos, atualização por passos e desenho."""
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)
    relogio = pygame.time.Clock()
    fonte = pygame.font.SysFont(None, 26)
    fonte_grande = pygame.font.SysFont(None, 72)

    mapas = carregar_fases()
    partida = nova_partida(mapas)
    recorde = carregar_recorde(CAMINHO_RECORDE)
    estado = INICIO
    rodando = True

    while rodando:
        tempo_do_frame = relogio.tick(FPS)

        # ---------- Eventos ----------
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False

                elif evento.key == pygame.K_RETURN and estado in (INICIO, FIM, VITORIA):
                    partida = nova_partida(mapas)
                    estado = JOGANDO

                elif evento.key == pygame.K_p and estado == JOGANDO:
                    estado = PAUSA
                elif evento.key == pygame.K_p and estado == PAUSA:
                    estado = JOGANDO

                elif evento.key in TECLAS_DIRECAO and estado == JOGANDO:
                    nova_direcao = TECLAS_DIRECAO[evento.key]
                    if not eh_direcao_oposta(nova_direcao, partida["direcao"]):
                        partida["proxima_direcao"] = nova_direcao

        # ---------- Atualização por passos ----------
        if estado == JOGANDO:
            partida["tempo_acumulado"] = partida["tempo_acumulado"] + tempo_do_frame
            diversidade = calcular_diversidade(partida["historico"])
            intervalo = intervalo_por_diversidade(diversidade)

            if partida["tempo_acumulado"] >= intervalo:
                partida["tempo_acumulado"] = 0
                estado = dar_um_passo(partida, mapas)

                if estado in (FIM, VITORIA) and partida["pontos"] > recorde:
                    recorde = partida["pontos"]
                    salvar_recorde(CAMINHO_RECORDE, recorde)

        # ---------- Desenho ----------
        if estado == INICIO:
            desenhar_tela_inicio(tela, fonte_grande, fonte)
        elif estado == FIM:
            desenhar_tela_final(tela, fonte_grande, fonte, "Fim de jogo", partida, recorde)
        elif estado == VITORIA:
            desenhar_tela_final(tela, fonte_grande, fonte, "Você venceu!", partida, recorde)
        else:
            desenhar_jogo(tela, fonte, partida, mapas)
            if estado == PAUSA:
                desenhar_texto_centralizado(tela, fonte_grande, "PAUSA", ALTURA_TELA // 2)

        pygame.display.flip()

    pygame.quit()