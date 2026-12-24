# 05 — Slow-mo e hitstop finais (valores de partida travados)

> **Decisão sob delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.” Valores travados para implementação/playtest; **reversível pelo autor** a qualquer momento. Plataformas finais: **Android + iOS + PC jogáveis**. Base numérica: `calculo-hits-hp.md` (DPS de contato 24,8; janela de combo 1,6 s; dano ×1→×3,65; HP 100→260; poção menor 35%).


Estes são os valores que o playtest valida — não proposta vaga. Se o playtest reprovar, ajusta-se **um parâmetro por iteração** e registra-se o novo valor aqui.

## Slow-mo

| Parâmetro | Valor travado |
|---|---|
| Gatilho 1 | **Esquiva perfeita**: esquiva iniciada ≤ **0,12 s** antes do impacto, dentro dos 0,22 s de invulnerabilidade, contra ataque telegrafado |
| Gatilho 2 | **Quebra de postura/placa** do chefão (janela longa de punição) |
| Duração | Esquiva perfeita: **0,8 s reais**. Quebra de postura: **1,0 s real** |
| Fator | Mundo/inimigos a **0,30×**; herói a **1,0×** (sem slow no herói) |
| Cooldown | **4,0 s** a partir do fim do slow-mo; quebra de postura **ignora** o cooldown, mas o reinicia |
| Timer de combo | Corre em **tempo real** durante o slow-mo (não pausa — pausar inflaria o contador sem risco) |
| Aura | Sem ganho extra por slow-mo; aura normal por golpe acertado |
| Áudio/visual | Pitch/tempo do áudio do mundo acompanha 0,30×; cor da aura do herói tinge as bordas da tela; sem flash branco |

Conta: em 0,8 s o herói encaixa 2 neutros (0,64 s) ou 1 esmagamento (0,65 s) — exatamente a ponte que converte leitura em punição e mantém o combo; o inimigo anda só 0,24 s do próprio tempo. Chefão ataca a cada ~4 s e esquiva perfeita sai em ~1/3 dos ataques de jogador bom ⇒ slow-mo ~1×/12 s, **6–7% do tempo de luta**: especial, não rotina. Impacto no tempo total: o herói não perde tempo (anda a 1,0×), então o slow-mo **não alonga** a luta; ele só desloca ~0,56 s de tempo inimigo por ativação (≈5 s numa luta de 265 s com ~9 ativações, absorvido pela janela de punição seguinte — dentro do ruído da banda ±20%).

## Hitstop (por tipo de golpe)

Congela herói **e** alvo atingido; **timer de combo pausa durante o hitstop** (senão golpe pesado puniria o próprio combo). Valores já em `ataques.csv` (`hitstop_ms`), iguais para os 5 heróis:

| Golpe | Hitstop |
|---|---:|
| Neutro 1 / Neutro 2 | **35 ms** |
| Neutro 3, cima (lançador), frente (investida), Slot 3 (projétil, no impacto) | **60 ms** |
| Baixo (esmagamento), Slot 1 (giro, 1× por swing, não por tick), Slot 2 | **90 ms** |
| Ultimate | **140 ms** (1×, no impacto principal — não por tick) |
| Golpe que mata (lacaio ou chefão) | **120 ms** (substitui o do golpe) |
| Acerto em ponto fraco exposto | **+20 ms** sobre o golpe, teto **160 ms** |
| Herói recebendo dano | **80 ms** (só herói e atacante) |

Conta de impacto: a rotação simulada de hits×HP **já inclui** esses hitstops no ciclo (DPS 24,8, swing médio 0,53 s) — ou seja, os tempos de luta calculados já pagam o hitstop; nada se soma depois. Numa luta de Lúcifer são ~175 swings × ~50 ms médios ≈ 8,8 s de congelamento distribuídos em 265 s (3,3%), que é o “peso” do golpe, não espera. Contra a janela de combo de 1,6 s: o maior hitstop comum (90 ms) é 5,6% da janela e o timer pausa nele — combo nunca quebra por hitstop. Multi-tick (giro 4, Ultimate 8) conta hits sem multiplicar hitstop, senão o giro travaria 360 ms e quebraria o ritmo.

## Critérios de playtest (passa/reprova)

- Esquiva perfeita reconhecida em ≥90% das esquivas iniciadas na janela de 0,12 s (telemetria), sem falso positivo em esquiva comum.
- Jogador mediano descreve o slow-mo como “ganhei tempo de bater”, não como “o jogo travou”; frequência medida entre 3–10% do tempo de luta de chefão.
- Nenhuma quebra de combo atribuível a hitstop/slow-mo no log (timer pausado no hitstop, real no slow-mo).
- Se reprovar: primeiro mexer **duração** (0,8→0,65 ou 1,0 s), depois fator (0,30→0,40×); cooldown só se a frequência passar de 10%.
