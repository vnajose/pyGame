# Bolha

Projeto final da disciplina de Introdução a Algoritmos (Engenharia de Software, PUC Minas, Coração Eucarístico, noite, 2026/2), desenvolvido com Python e Pygame a partir do template oficial da disciplina.

Tema: **IA no cotidiano e uso responsável**, com foco em **sistemas de recomendação e bolha de filtro**.

## Integrantes do grupo

- José Venâncio de Carvalho Freitas
- Yudy Samuell Magalhães Ramos
- Heithor Faustino Nunes dos Santos

Lucas Dutra Figueiredo participou da Entrega 1 e saiu do grupo antes da Entrega 2.

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo (loop, regras, algoritmo de recomendação e dados).
- `assets/`: imagens, fontes e sons.
- `data/`: mapas das fases (`fase1.txt`, `fase2.txt`) e recorde (`recorde.txt`).
- `tests/`: testes unitários com `pytest`.
- `docs/`: proposta inicial (`proposta.MD`) e relatório de desenvolvimento (`relatorio.md`).

## Descrição do jogo

Um Snake em que as comidas são conteúdos de cinco categorias: Esporte, Música, Games, Ciência e Notícias. Um "algoritmo de recomendação" observa o que a cobra come e passa a gerar mais comida da mesma categoria, como o feed de uma rede social. Se o jogador se fecha em uma categoria, a barra de diversidade cai, a cobra acelera no "modo vício" e a porta para a próxima fase não abre. No final, a tela mostra quantas comidas de cada categoria entraram no feed.

## Objetivo do jogador

Passar pelas portas das 2 fases mantendo o feed variado, sem perder todas as vidas.

## Regras do jogo

- O jogador começa com 3 vidas. Bater na parede, no próprio corpo ou na porta fechada tira 1 vida, e a cobra recomeça no início da fase com tamanho 3. Pontos e feed são mantidos.
- Há sempre 3 comidas na tela. Duas são escolhidas pelo algoritmo, que prefere as categorias mais comidas. A terceira, com contorno branco, é a comida "fora da bolha", da categoria de menor peso, ou seja, a menos comida.
- Cada comida vale 10 pontos. A comida "fora da bolha" vale 5 pontos extras (15 no total).
- Cada categoria começa com peso 1 e ganha +3 a cada comida. A chance de uma categoria aparecer é o peso dela dividido pela soma dos pesos.
- A diversidade conta as categorias diferentes entre as últimas 8 comidas, vezes 20 (de 20 a 100). Até a 5ª comida, ela fica em 100.
- Velocidade: 8 casas por segundo com diversidade 60 ou mais, 11 com 40 e 14 com 20 (modo vício).
- Porta: fica aberta (verde) com diversidade 60 ou mais e fechada (vermelha) abaixo disso. Fechada, funciona como parede.
- Fases: passar pela porta aberta da fase 1 leva à fase 2. Pontos, vidas e feed continuam de uma fase para a outra.
- Vitória ao passar pela porta aberta da fase 2, a última. Derrota ao perder todas as vidas.
- O recorde é salvo em `data/recorde.txt`.

## Controles

- Setas ou W, A, S, D: mudar a direção da cobra
- P: pausar
- Enter: iniciar ou reiniciar a partida
- ESC: sair do jogo

## Como executar o projeto

```bash
git clone https://github.com/vnajose/pyGame.git
cd pyGame
pip install -r requirements.txt
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Recursos externos

- Template oficial da disciplina: https://github.com/ICEI-PUC-Minas-PPL-CDIA/IntroAlgs_pygame_template. A estrutura de pastas, `src/sprites.py` e a spritesheet de exemplo vêm dele.
- pygame-ce (Pygame Community Edition), biblioteca gráfica, licença LGPL: https://pyga.me
- pytest, testes automatizados, licença MIT: https://pytest.org
- Ferramentas de IA generativa foram usadas como apoio, para tirar dúvidas, revisar código e organizar a documentação. Todo o código foi revisado pelo grupo, e cada integrante consegue explicar as partes que desenvolveu.
- Mapas, regras, cobra, comidas, porta e painel foram feitos pelo grupo, desenhados com `pygame.draw`, sem imagens, sons ou fontes externas.

## Decisões técnicas

As decisões são registradas a cada tarefa em `docs/relatorio.md`.
