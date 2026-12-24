# Blood Song — Dados além da fatia (proposta testada pelo pipeline)

> Frente 5, 2026-12-24. **Nesta PR a proposta mora em `docs/propostas/` para nao conflitar com a PR da migracao CSV (issue 4, outra frente), que ainda nao abriu; apos o merge dela, `dados/`+`ferramentas/` daqui substituem os da raiz (ver 'Como empilhar'). Nao e fonte de dados enquanto estiver aqui.** **Proposta**, não cânone: tudo que não vem de decisão
> do autor, ficha ou cálculo delegado está marcado `PROPOSTA` na nota da
> linha e com `status=parcial`; toda lacuna de autor é `PENDENTE` explícito
> no dado (306 linhas), nunca número disfarçado de decisão.
> Base: `../migracao-csv/` (cânone migrado, fatia 1–10) + `../calculo-hits-hp.md`
> (delegação do autor: hits×HP) + fichas do repo (`docs/fichas-personagens.md`,
> fichas 100/110/130/140 da PR #11). Não duplica PRs #10–#13: aplica os
> números do cálculo (#13) e as fichas (#11) aos dados, que nelas não entram.
> Regenerável: `python3 gerar_proposta.py` (determinístico, a partir da migração).

## Cobertura antes → depois

| Tabela | Antes (migração) | Depois (esta proposta) |
|---|---|---|
| Heróis com números | 1/5 (Alaric) | **5/5** (kits 10 golpes cada, DPS ±8%) |
| Lacaios com arquétipo/estreia/HP | 7/45 | **45/45** (9/estágio) |
| Chefões com HP/limiares | 1/16 (Guardião 650) | **16/16** (Guardião 850) |
| Fases em estrutura | 10/151 | **151/151** (estágio, cenário, encontros, chefão, checkpoints, duração) |
| Ataques | 27 | 135 (50 de herói, 45+ de lacaio, 34 de chefão) |
| Ondas | 72 linhas (fases 1–9) | 1.369 linhas (toda fase comum) |
| Progressão | — | `progressao.csv` 16 marcos (novo) |

## O que é cânone / proposta / pendente

**Cânone (autor/ficha, não mexido):** 151 fases/5 estágios (1–30, 31–60,
61–90, 91–120, 121–151); 5 heróis nomes/auras/armas; 45 lacaios nomes e
traços; 16 chefões nas fases 10/20/…/150/151, humanos 30/60/90/120,
Drácula e Lúcifer duas formas (limiar 0,5); 10 cenários (2/estágio, nomes
das fichas); fatia 1–10 com Alaric, 7 lacaios estreando 1–7, Guardião
65/35% invocando Galho-Vivo ≤2/≤4, sem fraqueza; janela de combo 1,6 s.

**Decisão calculada sob delegação (hits×HP, PR #13):** HP dos 16 chefões
(850…8.400) e limiares 0,65|0,35, invocações 100/110/130, Musgo-Corpo 130 /
Cobra 40, poção menor 35% do HP, multi-tick (`hits_contados`/`hitstop_ms`),
duração da fase 10 (120–210 s), faixas de HP de lacaio por tier/estágio,
razões de progressão (dano ×1,00→×3,65, HP herói 100→260).

**Proposta desta frente (`status=parcial`, nota `PROPOSTA`):**
- Heróis 2–5: HP/velocidade/pulo/esquiva e kit de 10 golpes escalado do
  Alaric (Roderick dano ×0,88/tempo ×0,85; Morgana ×0,97/×0,95; Calenor
  ×0,82/×0,80; Borin ×1,30/×1,25 — lento/pesado e rápido/leve conforme o
  cálculo). DPS medido na rotação do apêndice A: Alaric 24,8; Roderick 25,8
  (+4,1%); Morgana 25,6 (+3,2%); Calenor 25,4 (+2,5%); Borin 26,1 (+5,5%) —
  dentro do envelope ±8%. Nomes de golpe são proposta.
- Lacaios 38 restantes: arquétipo/tier lidos do traço da ficha (ex.:
  Estátua Acordada = tank/elite; Miragem-Falsa = support), HP = hits do
  tier (comum 4, rápido/distância 3, suporte/controle 7, elite 13) × 9,1 ×
  mult do meio do estágio; estreia Musgo 12 / Cobra 15 e 1 a cada 2 fases
  nos estágios 2–5 (31,33,…); velocidade/cooldown/telegrafia (≥0,45 s,
  elite ≥0,75 s), percepção, aura, peso de pressão (elite = 2); ataque
  principal com dano = % do HP do herói da época (comum ~7%, elite ~16%).
- Chefões: golpe leve 11% / pesado 20% do HP do herói na fase (teto de
  assinatura 25% do cálculo), telegrafias 0,6/0,9 s.
- Fases 11–151: cenário pelo corte proposto (metade do estágio em cada um
  dos 2 cenários; E5 núcleo externo 121–140, trono_ou_abismo 141–151),
  encontros por faixa (total 12–24 crescendo com estágio/posição, só
  lacaios já introduzidos, pressão ≤ `max_ativos` 4→5, ≤1
  controle/suporte simultâneo), checkpoints `inicio|meio|antes_arena_final`
  (chefão: `antes_da_arena`; 150/151 + reposição de 1 poção entre formas),
  duração comum 180–300 s, chefão = luta alvo + 30–90 s de entrada.
- Esquema: colunas novas opcionais `arma_principal`, `pocao_cura_*_pct`
  (heróis), `hits_contados`/`hitstop_ms` (ataques), `cenario_id`/
  `checkpoints` (fases) e tabela `progressao.csv`.

**PENDENTE do autor (explícito no dado, não inventado):**
1. Entrada narrativa e fase de desbloqueio de Roderick/Morgana/Calenor/Borin
   (`fase_desbloqueio` vazio) e aprovação dos kits/nomes de golpe.
2. Mecanismo de progressão (fragmentos/equipamento/nível) e recompensas das
   fases 11–151 (`recompensa = PENDENTE`), economia/loja.
3. Títulos das fases comuns 11–149 (`PENDENTE - titulo fase N`) e layout/
   spawns de cada arena; corte exato dos cenários e nome `trono_ou_abismo`
   (ficha diz "trono ou abismo").
4. Fichas mecânicas dos chefões sem ficha (20/30/40/50/60/70/80/90/120/150/
   151) e aprovação das fichas 100/110/130/140 (PR #11); fraqueza por aura
   (vazia em todos), nomes/mecânica dos golpes de chefão e de lacaio.
5. Comportamento detalhado dos 38 lacaios além do traço de uma linha;
   Espírito da Árvore Morta cura × buff (herdado da migração).
6. Frame data (janela ativa/knockback/atordoamento), VFX/SFX, cenas
   (sintaxe Umbra25D, Marco 0), percepção/telegrafia dos 3 lacaios
   `completo` da fatia (os 3 avisos do validador).
7. Playtest/portão da fatia antes de escalar: uptime real pode recalibrar
   HP de chefão pela fórmula do cálculo (só HP, nunca HP+dano juntos).
8. ID curto × completo de herói (herdado da migração).

## Testes (2026-12-24, nesta pasta)

```text
$ python3 ferramentas/validar_pacote.py dados --escopo completo
[AVISO] CSV-05 inimigos.csv [alcance_percepcao_m/telegrafia_s/cena] (3 lacaios completo da fatia)
Resumo: 0 erro(s), 3 aviso(s) (modo=dados, escopo=completo)   exit=0

$ python3 ferramentas/csv_para_umbra.py dados saida-json --escopo completo
[OK] herois: 5 · inimigos: 45 · ataques: 135 · chefoes: 16 · fases: 151 · progressao: 16
Resumo: 6 arquivo(s) JSON, 0 linha(s) pulada(s), 0 conflito(s)   exit=0
(2a execucao identica: exit=0, sem conflito)

$ python3 verificar_proposta.py
OK herois 5/5 · lacaios 45/45 · 9/estagio · chefoes 16/16 nas fases certas
OK fases 151/151 · 10 cenarios (2/estagio) · checkpoints 151/151
OK ondas somam o total esperado · nenhum lacaio antes da estreia
OK DPS dos 5 herois dentro de +-8% do Alaric · PENDENTE explicito: 306 linhas
exit=0

$ python3 ferramentas/validar_pacote.py ferramentas/exemplos/ok        exit=0
$ python3 ferramentas/validar_pacote.py ferramentas/exemplos/quebrado  exit=1 (10 erros plantados)
```

## Ajustes no validador/pipeline (documentados, só escala velha)

- `esquemas.py`: colunas/tabela novas acima; coluna opcional ausente não
  quebra CSV antigo; `progressao.csv` é tabela opcional (exemplos antigos
  seguem válidos).
- `validar_pacote.py`: aviso de HP de lacaio 300→500 (elite E5 chega a 456
  na faixa do cálculo) e de chefão 5.000→9.000 (Lúcifer 8.400); duração de
  fase de chefão aceita 120–360 s (luta alvo + entrada), fase comum segue
  180–300 s. Nenhuma regra de cânone foi afrouxada.
- `csv_para_umbra.py`: novo `--escopo completo` repassado ao validador
  (padrão continua `fatia-vertical`); gera também `progressao.json`.

## Como empilhar no GitHub

Esta proposta é **filha da migração CSV** (`../migracao-csv/`, outra frente):
os arquivos `dados/` e `ferramentas/` aqui substituem os de lá por inteiro.
Na `main` atual os CSVs ainda são do cânone antigo, então abrir PR direto
contra a `main` duplicaria/conflitaria com a PR da migração. Empilhamento:
1. merge da PR da migração (issue 4);
2. branch a partir daí com `dados/` + `ferramentas/` desta pasta +
   `gerar_proposta.py`/`verificar_proposta.py` (ex.: em `ferramentas/`) e
   este README como `docs/propostas/dados-alem-da-fatia.md`;
3. PR dessa branch contra a `main`, citando PR #11 (fichas) e #13 (cálculo).
Se a PR da migração já existir como branch, a branch desta frente nasce
dela (PR empilhada com base na branch da migração).
