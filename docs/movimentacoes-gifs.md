# Movimentações e GIFs — folha completa por herói

Formato aprovado pelo Alexsandro: folha de 12 quadros, proporção travada
(mesmo tamanho do personagem em todos os quadros), micromovimentos
intermediários entre poses-chave, traço Demon Slayer, GIF para aprovar a
fluidez; folha transparente é a fonte para o motor Umbra25D.
Cálculo de variação: `docs/calculo-variacao-golpes.md`.

> Binários (GIF/PNG/WebP) têm bloqueio conhecido no push pelo connector
> (só texto UTF-8). Os GIFs estão no pacote local em
> `referencias-design/animacao/gifs/`; no GitHub aparecem quando os binários
> forem enviados pela web ou git push do dono.

## Movimentos de cada herói principal × controle

| Movimento | Controle (PC / mobile) | Aplica-se |
|---|---|---|
| Idle / conversação | sem input / diálogo | 5 heróis |
| Andar | direcional leve | 5 |
| Correr | direcional mantido | 5 |
| Pular | botão pulo | 5 |
| Double jump | pulo no ar | 5 |
| Cair | — (gravidade assimétrica) | 5 |
| Dash | botão dash + direção | 5 |
| Esquiva/backdash (i-frames) | botão esquiva | 5 |
| Golpes neutros N-N-N | ataque ×3 | 5 (singular por herói) |
| Cima/lançador | cima + ataque | 5 |
| Frente/investida | frente + ataque | 5 |
| Baixo/esmagamento | baixo + ataque | 5 |
| Pós-dash | dash → ataque | 5 |
| Pós-esquiva | esquiva → ataque | 5 |
| Aéreo subida/descida | ataque no ar | 5 |
| Slots 1–4 / Ultimate | botões de especial | 5 |
| Dano (hurt) | ao ser atingido | 5 |
| Morte | HP zero | 5 |
| Respawn | checkpoint | 5 |
| Entrada/início de jogo | cutscene/pose | 5 |

## GIFs gerados nesta rodada

- Alaric — andar: `../referencias-design/animacao/gifs/alaric-andar.gif`
- Alaric — correr: `../referencias-design/animacao/gifs/alaric-correr.gif`
- Alaric — pular/double jump: `../referencias-design/animacao/gifs/alaric-pular-double-jump.gif`
- Roderick — golpe de machados: `../referencias-design/animacao/gifs/roderick-golpe-machados.gif`
- Alaric — golpe suave (rodada anterior): `../referencias-design/animacao/alaric-golpe-suave.gif`

![Alaric andar](../referencias-design/animacao/gifs/alaric-andar.gif)
![Alaric correr](../referencias-design/animacao/gifs/alaric-correr.gif)
![Alaric pular e double jump](../referencias-design/animacao/gifs/alaric-pular-double-jump.gif)
![Roderick machados](../referencias-design/animacao/gifs/roderick-golpe-machados.gif)

## Pendentes (próximas rodadas, limite de imagens)

Morgana, Calenor e Borin (todos os movimentos); Alaric e Roderick restantes
(idle/conversação, dash, esquiva, direcionais, pós-dash/esquiva, aéreos,
Slots, dano, morte, respawn, entrada). Total da folha: 20 movimentos ×
5 heróis = 100 GIFs.
