# 03 — Desbloqueio fino dos heróis 2–5

> **Decisão sob delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.” Valores travados para implementação/playtest; **reversível pelo autor** a qualquer momento. Plataformas finais: **Android + iOS + PC jogáveis** (supera a nota anterior de PC só como bancada). Base numérica: `calculo-hits-hp.md` (DPS de contato 24,8; 2,73 hits contados/s; janela de combo 1,6 s; dano ×1→×3,65; HP 100→260; poção menor 35%).


Entrada jogável por estágio já decidida pelo autor (Alaric E1, Roderick E2, Borin E3, Morgana E4, Calenor E5); fatia vertical (1–10) solo com Alaric. O que esta decisão fecha é o fino:

## Fase exata e condição

| Herói | Jogável a partir de | Condição narrativa + gameplay |
|---|---|---|
| **Roderick Arthurion** (azul/gelo) | **Fase 31** (1ª do E2) | Derrotar o Senhor da Floresta (f.30); cena de reencontro dos amigos de infância na saída da floresta; fase 31 é tutorial de estreia dele (machados + gelo contra areia/vento, sua fraqueza) |
| **Borin Stonefist** (amarela) | **Fase 61** (1ª do E3) | Derrotar o Sultão das Areias (f.60); Borin abre a passagem do castelo (forja/pedra); fase 61 ensina peso: swings lentos, dano por hit alto, contra pedra/espectral |
| **Morgana Salem** (roxa) | **Fase 91** (1ª do E4) | Derrotar o Senhor do Castelo (f.90); Morgana desfaz o selo do Submundo; fase 91 ensina chicote/espectral contra vazio |
| **Calenor Silvanthir** (verde) | **Fase 121** (1ª do E5) | Derrotar o Senhor do Submundo (f.120); Calenor guia a descida ao Núcleo; fase 121 ensina arco/mobilidade contra vazio/natureza podre |

Sem condição extra (nada de coletável obrigatório, dificuldade ou compra): venceu o chefão humano do estágio, o herói entra. Quem pula cutscene recebe o herói igual.

## Kit inicial ao entrar

- **Completo desde a estreia:** neutro 1/2/3, cima, frente, baixo (números já em `ataques.csv`), esquiva com os parâmetros próprios de `herois.csv`, janela de combo 1,6 s, aura 100 (+3 básico/+4 direcional).
- **Slot 1 e Slot 2 desbloqueados** na estreia; **Ultimate (Slot 4) desbloqueado** na estreia, nível conforme upgrade de grupo já comprado (ver economia).
- **Slot 3 desbloqueia 5 fases depois** (Roderick f.36, Borin f.66, Morgana f.96, Calenor f.126) ao coletar o fragmento de aura da fase — mesmo ritmo de ensino do Alaric (Slots nas fases 5/6/7/8 da fatia), sem repetir tutorial inteiro.
- Variantes de slot compráveis (economia) ficam disponíveis para o herói assim que ele entra, pelo preço do estágio dele.

## Catch-up de stats (conta explícita)

Progressão é **do grupo**, não por herói: `dano_mult` e HP base vêm de `progressao.csv` interpolados na fase atual; o herói aplica sua razão de HP (Alaric 100, Roderick 95, Morgana 90, Calenor 85, Borin 130 em `herois.csv`). Ninguém entra fraco nem precisa farmar nível:

| Herói | Fase | dano_mult | HP base (grupo) | HP do herói | Poção menor (35%) |
|---|---:|---:|---:|---:|---:|
| Roderick | 31 | ×1,27 | 119 | **113** (119×0,95) | 40 |
| Borin | 61 | ×1,74 | 153 | **199** (153×1,30) | 70 |
| Morgana | 91 | ×2,30 | 193 | **174** (193×0,90) | 61 |
| Calenor | 121 | ×2,90 | 229 | **195** (229×0,85) | 68 |

DPS de contato de cada um fica no envelope **±8%** dos 24,8 do Alaric (Borin: swings ~25% mais lentos, ~30% mais dano/hit, menos hits contados; Calenor o inverso) — os tempos de luta de hits×HP valem para qualquer herói, modulados só pela matriz de fraquezas (doc 02).

## Replay de fases antigas e troca de herói

- **Um herói jogável por vez**; troca só na tela de preparação (antes da fase), nunca no meio. Companheiros aparecem em cena/diálogo, sem IA de combate aliada (escopo fechado).
- Qualquer herói desbloqueado pode rejogar **qualquer fase já vencida**, inclusive chefões. Para não atropelar o design: em replay, `dano_mult` e HP são **limitados aos valores da fase rejogada** (progressão daquela fase × razão do herói) — Borin na fase 10 luta com números da fase 10, não com os do E3.
- Recompensa de replay: **25% da essência** de fase comum e **10%** de chefão, sem fragmento repetido (anti-farm, doc 04). Recordes de combo/tempo são **por herói**, então rejogar com herói novo tem objetivo próprio sem pagar poder.
- Morte/troca não apaga progresso: desbloqueio é permanente no save assim que o chefão humano cai.
