# Folha de tempos reconstruída (sem depender da M)

Data: 2026-12-26. Fonte: 65 GIFs finais locais de lacaios (13 sujeitos × 5 movimentos) + feel medido do passo 3 + rig do passo 4. Não é a folha dos GIFs de herói/chefão — esses binários seguem fora daqui (452/517).

| Movimento | n | Quadros | Duração ms (min–mediana–max) | Cadência típica ms/quadro |
|---|---:|---:|---:|---:|
| idle | 13 | 12 | 1320–1320–1320 | 110 |
| andar | 13 | 12 | 1080–1080–1080 | 90 |
| atacar | 13 | 12 | 840–840–840 | 70 |
| dano | 13 | 12 | 840–840–840 | 70 |
| morte | 13 | 12 | 1320–1320–1320 | 110 |

## Tempos de herói adotados (feel medido, passo 3 — contrato até A/B)

- Janela de combo: 1600 ms exata; hitstop leve 45 / pesado 75 / Crit 90 ms.
- Dash: 220 ms, i-frames 300 ms, recarga 1050 ms. Parry: janela ativa 180 ms, atordoamento 1100 ms, recarga 850 ms.
- Coyote 110 ms; buffer 140 ms; gravidade subida 2100 / queda 3000 / ápice 1200 px/s²; jump cut ×0,45.
- Rig: 21 ossos, 15 estados, 41 transições sem corte (pior salto comum 15,1°/frame).

## Fronteira
Sem os 180 principais e 112 de chefões não há cadência/frame ativo reais de herói/chefão nem A/B rig × GIF. Esta folha destrava produção e reteste com tempos medidos; quando/se os binários chegarem, conferir e ajustar dado do rig, não o GIF aprovado.
