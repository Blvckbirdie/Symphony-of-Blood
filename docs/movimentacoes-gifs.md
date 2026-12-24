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

## Análise Shadow Hunter: Lost World — movimentações que faltavam (2026-12-24)
Referências públicas do jogo (guias de chefões e descrições de combate): o combate dele é ataque normal + 3 habilidades equipadas + esquiva + pulo duplo + **dash aéreo**. Comparando com nossa folha de 20 movimentos, faltavam/adicionar:
- **Dash aéreo** (air dash) e permanecer no ar atacando para evitar ataques de chão (espinhos/fogo no solo).
- **Dash através do chefe** para as costas dele, abrindo janela de punição; esquiva perfeita seguida de contra-ataque.
- **Golpe de recuo** (atacar afastando-se) e **blink slash** (teleportar para trás do alvo) como variantes de movimentação ofensiva.
- Habilidades com efeitos extras: escudo ao segurar, invencibilidade breve ao conjurar, marca elemental que o próximo golpe detona.
- Janela de **stagger/atordoamento** do chefe como recompensa de leitura de padrão; telegrafia vermelha dos ataques dos chefões.
- Pose de vitória/resultado, coleta de item/alma e despertar de arma como animações de progressão.
Nossa folha já supera em: 4 Slots + Ultimate, golpes direcionais completos, pós-dash/pós-esquiva, dano localizado, combos 200–300 e movimentação singular por herói. Meta registrada: ultrapassar a animação de combate dele, sem copiar movimentos.

## Rodada 2026-12-24 (2) — Morgana, Calenor, Borin, Drácula humano
- Morgana — golpe de chicote: `../referencias-design/animacao/gifs/morgana-golpe-chicote.gif`
- Calenor — tiro de arco: `../referencias-design/animacao/gifs/calenor-tiro-arco.gif`
- Borin — esmagamento de machado: `../referencias-design/animacao/gifs/borin-esmagamento-machado.gif`
- Drácula (forma humana) — garra/capa: `../referencias-design/animacao/gifs/dracula-humano-garra.gif`

![Morgana chicote](../referencias-design/animacao/gifs/morgana-golpe-chicote.gif)
![Calenor arco](../referencias-design/animacao/gifs/calenor-tiro-arco.gif)
![Borin machado](../referencias-design/animacao/gifs/borin-esmagamento-machado.gif)
![Drácula humano](../referencias-design/animacao/gifs/dracula-humano-garra.gif)

### Pendentes após esta rodada
Folha total: 20 movimentos × 5 heróis = 100 GIFs + movimentos de chefe de
Drácula humano/monstro e Lúcifer humano/demônio. Feitos até aqui: Alaric
andar/correr/pular-double-jump/golpe suave, Roderick golpe de machados,
Morgana golpe de chicote, Calenor tiro de arco, Borin esmagamento,
Drácula humano garra. Faltam os demais movimentos de cada herói
(idle/conversação, dash, dash aéreo, esquiva, neutros completos,
direcionais, pós-dash/esquiva, aéreos, Slots 1–4, dano, morte, respawn,
entrada, vitória) e Drácula monstro, Lúcifer humano e Lúcifer demônio,
a produzir nas próximas rodadas pelo limite de imagens.

## Estrutura de diretório de movimentos (2026-12-24)
Produção organizada em `referencias-design/animacao/movimentos/`:
`principais/` (9: 5 heróis + Drácula humano/monstro + Lúcifer humano/demônio,
folha completa 20+), `chefes/` (14, ~8 movimentos cada) e `lacaios/`
(45, 5 movimentos cada). Hierarquia, regras e estado feito/falta em
`referencias-design/animacao/movimentos/MANIFESTO.md`. GIFs existentes
copiados para as pastas certas (originais mantidos em `gifs/`).
Novos nesta rodada: Drácula monstro (garra), Lúcifer humano (espada),
Lúcifer demônio (esmagamento) e Alaric dash aéreo.
