# Referências de design — Blood Song

Definido pelo Alexsandro em 2026-12-24: este repositório
(`Blvckbirdie/Symphony-of-Blood`) guarda o design do jogo — referências,
ficha técnica estética, agentes de design, dados e prompts. O outro
repositório (`Blvckbirdie/umbra25d`) é o motor, onde o jogo jogável é
desenvolvido. Ver `../docs/estrutura-repositorios.md`.

## Para que serve esta pasta

Guardar tudo que norteia o visual do jogo antes de ele virar asset no
motor: referências aprovadas, conceitos, estudos de animação e a ficha
técnica do conceito estético que o Alexsandro está criando. Quem produz
arte, animação ou UI — os agentes de design (`../agentes-design/`), os
Muses ou o Antigravity — lê daqui, não de conversas antigas.

Direção visual registrada pelo Alexsandro: **os traços do jogo têm que
parecer desenhos animados / anime**, com foco em animação. O detalhamento
(traço, paleta, proporções, timing) vem na ficha técnica estética dele —
até ela chegar, vale o guia de arte em `../docs/04-arte-animacao-ui.md` e
nenhuma referência nova vira cânone sem aprovação dele.

## Como organizar

| Pasta | O que guardar |
|---|---|
| `personagens/` | Concepts e referências dos 5 heróis, 45 lacaios e 16 chefões; turnarounds, expressões, armas, auras |
| `cenarios/` | Os 10 cenários (2 por estágio) e variações de iluminação/intensidade das trevas |
| `animacao/` | Estudos de movimento: keyframes, timing, flipbook, referências de desenho animado/anime |
| `ui/` | HUD, menus, diálogos, ícones, telas |
| `ficha-tecnica/` | A ficha técnica do conceito estético do Alexsandro (aguardando) e o modelo de campos |

Regras de organização:

- Nome de arquivo em português sem acento, com o sujeito primeiro:
  `alaric-concept-v1.png`, `cenario-floresta-densa-v2.png`,
  `galho-vivo-animacao-ataque.gif`.
- Cada referência aprovada ganha uma linha no README da subpasta: o que é,
  quem aprovou e o que nela é cânone (traço, cor, proporção).
- Referência rejeitada não fica misturada: ou sai, ou vai marcada
  `rejeitada-` no nome, com o motivo registrado.
- Nada aqui é asset final do jogo: asset final nasce no repo do motor a
  partir destas referências, seguindo o pipeline de arte dos docs 04.

## Regra de imagens 4-por-imagem

Observação do Alexsandro nas fichas de personagens, para economizar
geração de imagens:

- **4 personagens por imagem** (2 em cima, 2 embaixo);
- **4 cenários por imagem** (um de cada estágio principal);
- cada estágio tem dois cenários distintos (ex.: floresta densa → pântano),
  5 estágios × 2 = 10 cenários; as 150 fases repetem esses cenários com
  variações de iluminação e intensidade das trevas.

Plano já calculado na reconciliação das fichas
(`../docs/umbra25d/06-reconciliacao-fichas.md`): 76 sujeitos em 21 imagens
(heróis 2, lacaios+chefões 3 por estágio, estágio 5 com formas duplas 4,
cenários 3), começando pela trava de estilo. Concept em grade não substitui
sprite nem animação — serve de referência aprovada para produzir depois.

## Estado em 2026-12-24 (noite)

- Traço aprovado pelo Alexsandro: Demon Slayer (tinta forte, auras
  elementais em fitas); Alaric e Lúcifer de cabelo branco (Lúcifer homem),
  Morgana sem chapéu, espada do Alaric maior e crescendo até +30%.
- `personagens/`: folhas de referência de todos os personagens +
  `transparentes/` com 69 PNGs individuais sem fundo (ver README da pasta,
  incluindo bloqueio de push de binários).
- `cenarios/cenarios-estagios-1-2.webp`: floresta densa, pântano, deserto
  de miragem e ruínas (4-por-imagem).
- `ui/`: `tela-inicial.webp`, `tela-carregamento.webp`,
  `configuracao-golpes.webp`. Faltam para a próxima rodada: menu de
  compra/loja, mapas/seleção de fases, construção de runas e tela de
  controles.
