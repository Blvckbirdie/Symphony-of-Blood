# 04 — Progressão e economia

> **Decisão sob delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.” Valores travados para implementação/playtest; **reversível pelo autor** a qualquer momento. Plataformas finais: **Android + iOS + PC jogáveis**. Base numérica: `calculo-hits-hp.md` (DPS de contato 24,8; janela de combo 1,6 s; dano ×1→×3,65; HP 100→260; poção menor 35%).


## Moedas/recursos (só dois, sem pay-to-win)

1. **Essência** — moeda comum, ganha jogando, gasta em poções e upgrades. **Não é vendida por dinheiro real**; nenhum item de poder é comprável com dinheiro. Se um dia houver compra no jogo, é decisão nova do autor e fora desta economia.
2. **Fragmentos da Blood Song** — 1 por chefão derrotado pela primeira vez (16 no total), **não gastáveis**: são a trava de progressão que libera tiers de upgrade por estágio (e a chave narrativa do ritual). Farm não gera fragmento.

A progressão de poder em si (dano ×1→×3,65, HP 100→260) continua **automática por fase** (`progressao.csv`) — essência compra conforto e variação (poções, bolsa, variantes, potência de slot/Ultimate dentro do teto calculado), nunca o direito de acompanhar a curva. Quem não gastar nada ainda fecha a campanha no tempo calculado; quem gastar tudo ganha no máximo ~+6% de DPS total (conta abaixo).

## Fontes (ganhos)

| Fonte | E1 | E2 | E3 | E4 | E5 |
|---|---:|---:|---:|---:|---:|
| Essência média por lacaio (mix comum/suporte/elite) | 5 | 7 | 10 | 13 | 17 |
| Bônus de concluir fase comum | 40 | 60 | 85 | 115 | 150 |
| Chefão (1ª vitória) | 250 | 400 | 600 | 850 | 1.200 (+600 em Drácula/Lúcifer) |
| Ganho típico por fase comum | ~109 | ~171 | ~264 | ~374 | ~567 |
| **Total do estágio (27 fases comuns + chefões)** | **3.705** | **5.830** | **8.935** | **12.649** | **20.114** |

Detalhe por lacaio (para o CSV): comum = valor médio do estágio arredondado à tabela `dados/economia.csv`; rápido/à distância = comum; suporte/controle = **×2**; elite/tanque = **×4**. A média ponderada do mix (70/20/10) é o “valor médio” acima. Replay: fase comum **25%**, chefão **10%** e sem fragmento.

## Custos

| Item | Preço (essência) | Trava |
|---|---:|---|
| Poção menor (cura 35%) | 25 / 40 / 60 / 85 / 115 por estágio da loja | — |
| Poção maior (cura 70%) | 55 / 90 / 135 / 190 / 260 | desbloqueada na fase 7 |
| Bolsa 2→3 poções | 600 | após fase 40 |
| Bolsa 3→4 poções | 1.800 | após fase 100 |
| Potência de Slots I/II/III/IV (+10% dano de Slots cada, grupo) | 800 / 1.500 / 2.400 / 3.800 | E2/E3/E4/E5 (fragmentos) |
| Ultimate ×1,2 / ×1,4 / ×1,6 / ×1,8 (grupo, teto 8% do HP do chefão) | 1.000 / 1.800 / 3.000 / 4.500 | E2/E3/E4/E5 |
| Variante de slot (1 por slot por herói = 15) | 300 Alaric · 450 Roderick · 650 Borin · 900 Morgana · 1.200 Calenor (cada) | herói desbloqueado |

Respec/troca de variante equipada: **grátis**, na preparação. Checkpoint de chefão repõe o mínimo de poções (2 até f.120, 3 de f.130) sem custo — poção comprada é margem acima do mínimo, não pedágio para tentar o chefão.

## Conta da campanha inteira (validada por script)

`dados/validar_economia.py` lê `fases.csv` (151 fases) e confere:

- **Ganhos totais: 51.233** de essência (soma da tabela acima).
- **Comprando tudo** (bolsa 2.400 + potência de slots 8.500 + Ultimate 10.300 + 15 variantes 10.500 = **31.700**) + consumo estimado de poções (0,8 menor + 0,15 maior por fase comum; 2 menores + 0,5 maior por chefão = **13.382**) = **45.082 gastos**.
- **Sobra: 6.152 (12,0% dos ganhos)** — campanha paga tudo sem farm, com folga para mortes/replays; jogador que não compra todas as variantes sobra bem mais. Saída do script registrada em `dados/validacao-economia.txt`.

Impacto de poder no teto: Slots são ~15% do DPS de contato; +40% neles = **+6% de DPS total** (luta de chefão −5,7% no máximo, dentro da banda ±20%). Ultimate ×1,8 no Lúcifer ≈ 394 de dano = 4,7% do HP, abaixo do teto duro de 8% — nenhum upgrade pula segmento de luta.

## Anti-farm (por construção, não por punição)

- Replay rende 25%/10% e **não** dá fragmento: rejogar fase do E5 rende ~131 de essência em ~4 min contra ~524 de uma fase nova — avançar sempre paga ~4× mais por minuto.
- Tiers de upgrade travados por fragmento/estágio: farmar E1 não compra poder de E4, por mais essência que junte.
- Sem energia, sem timer, sem moeda premium, sem caixa aleatória. Dificuldade maior pode dar **+25% de essência** (conforto, não poder exclusivo): nenhum item é exclusivo de dificuldade.
