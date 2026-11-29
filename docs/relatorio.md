# Relatório de Desenvolvimento

Este documento registra cada tarefa feita no projeto **Bolha**: o que foi feito, como o código ficou e como a arquitetura evoluiu. Ele é atualizado ao final de toda tarefa, para que o grupo possa revisar e entender cada mudança antes de cada entrega.

- Integrantes: José Venâncio de Carvalho Freitas, Yudy Samuell Magalhães Ramos e Heithor Faustino Nunes dos Santos. Lucas Dutra Figueiredo participou da Entrega 1 e saiu do grupo antes da Entrega 2.
- Repositório: https://github.com/vnajose/pyGame
- Disciplina: Introdução a Algoritmos, Engenharia de Software, PUC Minas, Coração Eucarístico, noite, 2026/2

## Cronograma

| Etapa | Prazo | Situação |
|---|---|---|
| Entrega 1: proposta em `docs/proposta.MD` | 15/11/2026 | Concluída. Proposta aprovada, publicada no GitHub e enviada no Canvas |
| Atividade individual: docstrings e testes | 14 ou 15/11/2026 | Fora deste repositório. Cada integrante fez a sua |
| Entrega 2: versão parcial executável | 22/11/2026 | Concluída. Algoritmo de recomendação, loop principal, mapa da fase 1 e desenho (Tarefas 4 e 5) |
| Entrega 3: jogo completo, documentação e testes | 29/11/2026 | Em fechamento. Porta, troca de fase, vitória, testes e documentação (Tarefas 6 e 7). Faltam os arquivos listados em Pendências |
| Apresentação | Semana de 30/11/2026 | A preparar |

As entregas são feitas no Canvas, enviando o repositório em arquivo zip.

## Estado atual da arquitetura

O jogo segue a organização planejada na seção 15 da proposta, com duas diferenças: não existe `data/categorias.csv`, porque as categorias ficaram em `src/config.py`, e há 2 fases em vez de 3.

```text
main.py                     -> chama executar_jogo()
src/config.py               -> todas as constantes: grid, regras, categorias, pesos, diversidade, velocidades, cores, porta e caminhos
src/jogo.py                 -> loop principal, estados (início, jogando, pausa, fim e vitória), controles, passo da cobra e troca de fase
src/funcoes.py              -> regras puras da cobra: movimento, colisões, porta, pontos, vidas e vitória
src/recomendacao.py         -> o "algoritmo": pesos, sorteio, diversidade, velocidade, porta aberta e geração das comidas
src/dados.py                -> leitura e validação dos mapas, início, porta e células livres, e recorde
src/desenho.py              -> desenho do mapa, da porta, da cobra, das comidas e do painel
src/sprites.py              -> recorte da spritesheet, mantido do template
data/fase1.txt, fase2.txt   -> mapas das fases (# parede, . livre, S início, P porta)
data/recorde.txt            -> melhor pontuação
tests/test_funcoes.py       -> 24 testes das regras da cobra
tests/test_recomendacao.py  -> 17 testes do algoritmo
```

**Como os módulos conversam.** O `jogo.py` guarda o estado da partida em um dicionário (`fase`, `cobra`, `direcao`, `comidas`, `pesos`, `historico`, `pontos`, `vidas`). A cada passo, `dar_um_passo()` usa `funcoes.py` para mover a cobra e testar colisões, `recomendacao.py` para decidir se a porta está aberta e gerar as comidas, e `dados.py` para saber onde estão o início e as células livres. O `desenho.py` só lê o estado e desenha. Nenhuma regra depende do Pygame, por isso pode ser testada com `pytest`.

**`src/funcoes.py`** (Heithor, Entrega 3): `criar_cobra_inicial`, `eh_direcao_oposta`, `proxima_posicao`, `mover_cobra` (devolve uma lista nova, sem alterar a original), `fora_do_mapa`, `bateu_na_parede`, `bateu_na_porta`, `bateu_no_corpo`, `encontrar_comida`, `calcular_pontos`, `calcular_pontos_comida` (10, ou 15 para a comida "fora da bolha"), `tomar_dano`, `jogador_perdeu` e `venceu(fase_atual, total_fases)`.

**`src/recomendacao.py`** (Heithor, Entregas 2 e 3): `criar_pesos_iniciais`, `reforcar_categoria` (+3 no peso e entrada no histórico), `escolher_categoria(pesos, sorteio)` (função pura, recebe o número aleatório), `categoria_menor_peso`, `categoria_favorita`, `porcentagem_categoria`, `calcular_diversidade`, `intervalo_por_diversidade`, `sortear_posicoes`, `gerar_comidas` (2 comidas pelos pesos e 1 "fora da bolha", da categoria de menor peso) e `porta_aberta(diversidade)`.

**`src/dados.py`** (Yudy, Entrega 2): `salvar_recorde`, `carregar_recorde`, `carregar_mapa` (valida 27 linhas por 40 colunas, caracteres válidos, um único `S` e paredes nas bordas), `encontrar_inicio`, `listar_celulas_livres` e `encontrar_porta`.

**`src/desenho.py`** (Yudy, Entrega 2): `desenhar_mapa`, `desenhar_cobra`, `desenhar_comidas` (cor e letra da categoria, contorno branco na comida "fora da bolha"), `desenhar_painel` (pontos, vidas, fase, barra de diversidade e a frase do algoritmo) e `desenhar_porta` (verde aberta, vermelha fechada). Se `desenhar_grafico_feed` existir, o `jogo.py` usa o gráfico na tela final. Se não, mostra a contagem do feed em texto.

**`src/jogo.py`** (Heithor, Entregas 2 e 3, com integração do Yudy): `carregar_fases`, `nova_partida`, `colocar_cobra_no_inicio`, `perder_vida`, `passar_pela_porta`, `dar_um_passo`, as telas de início (com as regras), jogo, pausa, fim e vitória, e o loop `executar_jogo()`. A cobra anda por passos: o tempo dos quadros se acumula até chegar ao intervalo dado pela diversidade.

---

## Registro de tarefas

### Tarefa 1: repositório na conta pessoal e recomeço (11/11 a 13/11/2026)

**O que foi feito**

- O repositório foi recriado em **vnajose/pyGame**, a conta pessoal, a partir do template oficial `ICEI-PUC-Minas-PPL-CDIA/IntroAlgs_pygame_template`. O repositório antigo, criado por engano na conta da empresa, foi apagado.
- Uma primeira proposta, chamada "Confere Aí!", chegou a ser publicada. Quando o grupo se formou e escolheu outro tema, a branch `main` voltou ao commit inicial do template. Essa proposta antiga está guardada fora do repositório, no arquivo `pyGame-backup-confere-ai.bundle`, para consulta.

**Como ficou o código:** nenhuma mudança. O template roda sem erros e os 6 testes passam.

### Tarefa 2: Entrega 1, proposta do Bolha (13/11/2026)

**O que foi feito**

- A ideia do grupo, um Snake com sistemas de recomendação, foi transformada em `docs/proposta.MD`. O arquivo cobre as 14 seções do template e acrescenta três que o enunciado exige e o template não tinha: organização inicial do código, recursos e declaração de originalidade.
- As ideias do grupo viraram regras com números concretos, para que possam ser testadas. A tabela abaixo mostra cada uma.
- O `README.md` recebeu o nome do jogo, a descrição, as regras e os controles planejados.
- Foi criado um `.gitignore` para não versionar o ambiente virtual e os arquivos de cache.

**Como as ideias do grupo viraram regras**

| Ideia do grupo | Regra proposta |
|---|---|
| O algoritmo gera mais comida do que você come | Cada categoria começa com peso 1 e ganha +3 a cada comida. A chance de uma categoria é o peso dela dividido pela soma dos pesos. |
| A tela inteira vira games | Com 5 comidas de Games, o peso é 16 contra 1 de cada outra, ou seja, 80% de chance de Games. |
| Barra de diversidade | Categorias diferentes entre as últimas 8 comidas, vezes 20. Fica em 100 até a 5ª comida. |
| Portas que só abrem com diversidade alta | A porta abre com diversidade 60 ou mais, ou seja, 3 categorias nas últimas 8. Fechada, ela é parede. |
| Modo vício | 8 casas por segundo com diversidade 60 ou mais, 11 com 40 e 14 com 20. |
| Gráfico do feed | Barras por categoria na tela final, a porcentagem da categoria mais comida e a diversidade média. |

**Decisões tomadas pelo agente, que o grupo deve confirmar**

- **Comida "fora da bolha":** das 3 comidas na tela, uma é sempre de uma categoria diferente da favorita. Sem isso, a bolha poderia ficar impossível de quebrar e o jogo travaria o jogador.
- **Bônus de explorar:** +5 pontos ao trocar de categoria. Isso faz a diversidade valer a pena também na pontuação.
- **Transparência:** o painel mostra o que o algoritmo "acha" que o jogador gosta. Isso liga o jogo ao aspecto de uso responsável.
- **Vidas em vez de morte imediata:** o Snake clássico acaba na primeira batida. Com 3 vidas, o jogador consegue chegar às fases seguintes.
- **Escopo mínimo de 2 fases:** a fase 3 fica como melhoria, caso falte tempo.

**Como ficou o código:** nenhuma mudança em `src/`. A Entrega 1 é só planejamento.

**Decisões técnicas registradas para a Entrega 2**

- O algoritmo de recomendação vai ficar em um módulo próprio, `src/recomendacao.py`, só com funções puras. Isso facilita os testes e permite dividir o trabalho entre os integrantes.
- O sorteio vai usar `escolher_categoria(pesos, sorteio)`, com o número aleatório recebido como parâmetro.
- A cobra vai andar por passos com intervalo de tempo, e não a cada quadro. Assim a velocidade pode mudar com a diversidade.
- As fases ficam em arquivos de texto lidos como matriz, o que cobre os requisitos de arquivos e de estruturas de dados.

**Sugestão de divisão para a Entrega 2**

| Parte | Arquivos |
|---|---|
| Movimento da cobra, colisões e vidas | `src/funcoes.py`, `src/jogo.py` |
| Algoritmo de recomendação e diversidade | `src/recomendacao.py` e testes |
| Fases e arquivos | `src/dados.py`, `data/fase*.txt`, `data/categorias.csv` |
| Desenho, painel e gráfico do feed | `src/desenho.py` |

**Como revisar:** leia `docs/proposta.MD` inteira, principalmente as regras da seção 7 e as decisões acima. Os números de pontos, pesos, velocidades e limites podem ser ajustados agora sem nenhum custo.

---

### Tarefa 3: aprovação e publicação da proposta (15/11/2026)

**O que foi feito**

- O grupo aprovou a proposta do Bolha, incluindo as decisões tomadas pelo agente, sem mudanças.
- As mudanças da Entrega 1 foram registradas em um commit e enviadas para **vnajose/pyGame**.
- Foi gerado o arquivo `pyGame-entrega1.zip`, com o conteúdo do repositório, para envio no Canvas. Ele fica fora do repositório, na pasta `Documents/PessoalJose/Projects`.
- Os nomes dos demais integrantes ainda não foram informados e continuam como "a preencher". Quando chegarem, os três documentos serão atualizados e o zip será gerado de novo.

**Como ficou o código:** nenhuma mudança em `src/`.

**Próximo passo:** a Entrega 2, até 22/11/2026, pede a janela do Pygame, o loop principal, os controles básicos, pelo menos uma interação funcional e um elemento da mecânica temática. O plano é começar pelo algoritmo de recomendação em `src/recomendacao.py`, com testes, e pela cobra andando no grid.

---

### Tarefa 4: saída do Lucas e redivisão do trabalho (antes de 22/11/2026)

**O que foi feito**

- Lucas Dutra Figueiredo saiu do grupo antes da Entrega 2. Ele participou da Entrega 1 e ficaria com movimento da cobra, colisões e vidas (`src/funcoes.py`).
- O grupo seguiu com três integrantes. A parte do Lucas foi coberta primeiro por um plano B provisório e depois assumida pelo Heithor na Entrega 3.

| Integrante | Parte |
|---|---|
| Heithor | Algoritmo de recomendação, loop principal, regras da cobra, porta, fases e testes |
| Yudy | Mapas, leitura de arquivos e desenho |
| José | Documentação, entregas no Canvas e apresentação |

---

### Tarefa 5: Entrega 2, versão parcial executável (22/11/2026)

**O que foi feito**

- **Heithor** (branch `recomendacao`, PR #1): criou `src/recomendacao.py` com o algoritmo de pesos, a diversidade, a velocidade do modo vício e a geração das comidas, com 14 testes em `tests/test_recomendacao.py`. Reescreveu o `src/jogo.py` com o loop principal, os estados e os controles e passou todos os números do jogo para `src/config.py`. Criou `src/provisorio.py`, um plano B com versões simples das partes ainda não entregues, para o jogo rodar enquanto isso.
- **Yudy** (branch `yudy`): criou `data/fase1.txt`, a leitura e validação do mapa em `src/dados.py` e o desenho do mapa, da cobra, das comidas e do painel em `src/desenho.py`. Depois integrou o mapa e o desenho ao `jogo.py`, no lugar do plano B.

**Como ficou o código:** o jogo abre a janela, a cobra anda pelo mapa da fase 1, come as comidas, e o painel mostra pontos, vidas, diversidade e a frase do algoritmo. A cobra acelera com diversidade baixa.

**Decisões técnicas**

- O sorteio recebe um gerador (`random` no jogo, `random.Random(semente)` nos testes), para os testes darem sempre o mesmo resultado.
- Todas as constantes ficaram em `src/config.py`, sem números soltos no código.
- As categorias, cores e letras ficaram em `config.py` e não em `data/categorias.csv`. O arquivo não foi criado.

---

### Tarefa 6: Entrega 3, porta, troca de fase e vitória (29/11/2026)

**O que foi feito**

- **Heithor**: reescreveu `src/funcoes.py` com as regras da cobra (movimento, colisões, porta, pontos, vidas e vitória), substituindo as funções do template. Criou 24 testes em `tests/test_funcoes.py`, que substituem o `test_logica.py` do template. Incluiu `porta_aberta()` no algoritmo e, no `jogo.py`, a porta, a troca de fase e as telas de fim e de vitória com o feed. Removeu o `src/provisorio.py`, que não era mais necessário.
- A tela inicial passou a mostrar as regras do jogo. Uma primeira versão ficou no commit "Adiciona regras do jogo na tela inicial" (25/11, branch `yudy`), que não entrou na `main`. A versão da `main` está na lista `REGRAS` do `jogo.py`.

**O que mudou em relação à proposta**

| Proposta | Jogo final | Motivo |
|---|---|---|
| +5 pontos ao trocar de categoria | +5 pontos na comida "fora da bolha" | Premia quem sai da bolha de propósito, e não quem só alterna entre duas categorias |
| 3 fases | 2 fases (`CAMINHOS_FASES` em `config.py`) | Escopo mínimo da seção 13. A fase 3 era melhoria |
| `data/categorias.csv` | Categorias em `config.py` | Código mais simples e um arquivo a menos para validar |
| Gráfico do feed em barras | Contagem em texto, com gráfico opcional | O `jogo.py` usa `desenhar_grafico_feed` se ele existir |

**Regras finais:** 3 vidas. Parede, corpo ou porta fechada tiram 1 vida. Comida vale 10 pontos, ou 15 se for a "fora da bolha". A porta abre com diversidade 60 ou mais. Passar pela porta aberta da fase 1 leva à fase 2, e passar pela da fase 2 dá a vitória. Pontos, vidas e feed continuam entre as fases.

---

### Tarefa 7: documentação final (29/11/2026)

**O que foi feito (José)**

- `README.md`: retirada a situação "Entrega 1". Atualizadas as regras (porta, fases, vitória e bônus), os integrantes e os recursos externos (template, pygame-ce, pytest e IA como apoio).
- `docs/proposta.MD`: preenchidos os nomes. Os pontos que mudaram estão marcados com **[Mudou]**, mantendo o texto original da proposta como registro.
- `docs/relatorio.md`: cronograma, Tarefas 4 a 7 e arquitetura atualizados.

**Como ficou o código:** nenhuma mudança em `src/`.

---

## Pendências

- [x] Preencher os nomes dos integrantes na proposta, no README e neste relatório.
- [x] Revisar a proposta com o grupo e confirmar as decisões do agente.
- [x] Publicar no GitHub e gerar o zip para o Canvas.
- [x] Enviar o zip da Entrega 1 no Canvas.
- [ ] **Heithor: enviar os arquivos que ficaram fora do commit "Porta, troca de fase e vitória".** Na `main`, o jogo e os testes não rodam: `src/recomendacao.py` está com o conteúdo do `config.py`, faltam `encontrar_porta` em `src/dados.py` e `desenhar_porta` em `src/desenho.py`, falta `data/fase2.txt`, e os mapas precisam ter a porta (`P`), que o `carregar_mapa` também precisa aceitar.
- [ ] Decidir se a branch `yudy` (commit "Adiciona regras do jogo na tela inicial") ainda precisa de merge ou pode ser apagada, já que a `main` tem a lista `REGRAS`.
- [ ] Rodar `python main.py` e `python -m pytest` na `main` depois dos ajustes, gerar o zip e enviar a Entrega 3 no Canvas.
- [ ] Atualizar `src/README.md`, `tests/README.md` e `data/README.md`, que ainda descrevem o template.
- [ ] Preparar a apresentação da semana de 30/11/2026.
