# Blood Song — Cálculo hits × HP para luta imersiva

> Frente level design / balanceamento / QA, 2026-12-24.
> **Delegação do autor (2026-12-24):** “a decisão de hits HP você pode calcular
> o que seria melhor pra manter uma luta mais imersiva.”
> Itens marcados **[DECISÃO CALCULADA]** foram fechados sob essa delegação.
> Itens marcados **[PROPOSTA]** são sistemas/mecanismos derivados do cálculo,
> mas fora do escopo literal da delegação — aguardam autor/playtest.
> Nenhuma escrita no GitHub foi feita; a seção 9 lista o que muda nos CSVs
> para o coordenador aplicar via PR, se aprovado.
>
> Fontes: `retomada/02-game-design.md`, `retomada/04-level-qa.md` (diagnóstico
> D-09), `migracao-csv/dados/*.csv` (valores atuais), `fichas-chefoes-100-110-130-140.md`,
> `repos/symphony/docs/calculo-variacao-golpes.md` e
> `repos/symphony/animacao-lab/dados/movimento.json` (gravidade/hitstop do motor).

## 1. Resumo da decisão

**[DECISÃO CALCULADA]** A meta de 200–300 hits **não é um alvo único nem vale
para todo inimigo**. Ela é o **teto de uma curva**: o número de hits para
matar (HTK) cresce por tier, de 3–5 hits num lacaio comum até ~250 hits no
Lúcifer, enquanto o **tempo de luta** cresce de ~1–2 s de contato (lacaio) a
~4,5 min (Lúcifer). Combo longo sem luta arrastada se consegue com três
alavancas, nenhuma delas sendo “inflar HP de lacaio”:

1. **HP derivado de tempo de luta × uptime**, não de hits desejados
   (§3): `HP = tempo_alvo × uptime × DPS_de_contato × mult_dano_do_herói`.
2. **Granularidade de contagem** (§2.2): Slots e Ultimate contam como
   multi-tick (giro 4, investida aprimorada 2, Ultimate 8), elevando os hits
   contados por segundo de 1,88 para 2,73 **sem mudar dano nenhum**.
3. **Progressão em razão constante** (§5): dano do herói ×3,65 e HP do herói
   ×2,6 do início ao fim; o HP dos chefões cresce um pouco mais rápido que o
   dano, e é esse excedente que vira hits a mais por tier.

Consequências diretas:

- **HP dos 7 lacaios da fatia não muda.** Eles já estão na faixa certa
  (2–12 hits); o diagnóstico D-09 não era culpa deles.
- **Guardião da Floresta: 650 → 850 HP** (~94 hits contados; ~110 contando os
  até 4 Galhos invocados). É o pico da fatia e ensina o marco de 100 hits.
- **200+ hits num único chefão só a partir da Besta Primordial (140)**;
  antes disso, 200 é alcançável em arena densa tardia ou chefão + invocados.
  Na fatia vertical, o teto honesto é ~70 hits numa fase inteira encadeada
  (§4.3) — cobrar 200 no aceite da demo continua errado, como dizia o D-09.
- **Janela de combo fixa de 1,6 s fica; decay/anti-spam do lab é rejeitado**
  (§6.1) — com a cadência real de golpes ele quebraria o combo por construção
  justamente nas lutas de chefão.

## 2. A conta-base: quanto dano e quantos hits por segundo

### 2.1 Rotação de contato simulada

Valores atuais de `ataques.csv` (Alaric): neutro 8/8/12 em 0,32/0,32/0,45 s;
cima 10/0,50 s; frente 12/0,45 s; baixo 18/0,65 s; Slot 1: 16, cd 6 s;
Slot 2: 20, cd 8 s; Slot 3: 22, cd 10 s + 15 de aura; Ultimate: 60/1,60 s,
barra cheia. Aura: +3 básico, +4 direcional (`herois.csv`).

Simulação de 600 s de contato contínuo (script no Apêndice A): rotação mista
NNN + direcionais, Slots sempre que saem do cooldown, Ultimate quando a aura
enche, **hitstop incluído no ciclo real** (35 ms golpe leve, 60 ms neutro 3/
direcional, 90 ms baixo/Slot, 140 ms Ultimate — **[PROPOSTA]** de calibragem
a partir dos ~100 ms de referência do motor):

| Métrica (contato contínuo, escala Estágio 1) | Valor |
|---|---:|
| NNN puro: 28 de dano / 1,09 s | DPS 25,7 · 2,75 hits/s · 9,33 dano/hit |
| Rotação mista com hitstop | **DPS 24,8** · 1,88 swings/s |
| Hits contados/s **sem** multi-tick | 1,88 (dano/hit contado 13,2) |
| Hits contados/s **com** multi-tick (§2.2) | **2,73** (dano/hit contado **9,1**) |
| Ultimate na rotação | 1 a cada ~29 s de contato (~80 s reais em chefão) |

Duas leituras importantes:

- **DPS de contato ≈ 25** é a régua de tudo. Um alvo de 650 HP morre em
  650/24,8 ≈ **26 s de contato**; se a luta dura 2 min, o jogador passou só
  ~22% do tempo acertando — o resto é espera, não imersão. É por isso que o
  HP atual do Guardião e a duração prometida de 2–3,5 min não fecham juntos.
- **Uptime** (fração da luta acertando) é a variável que separa “luta longa
  imersiva” de “esponja”: com janelas de punição de 1,4–1,8 s por ciclo de
  ataque do chefão (~4 s) mais acertos oportunistas durante a telegrafia, o
  uptime saudável de chefão fica em **34–37%**. Abaixo de 30% a luta vira
  espera; acima de 45% o chefão não impõe respeito.

### 2.2 Multi-tick: contar hits sem inflar dano **[DECISÃO CALCULADA]**

| Golpe | Dano (inalterado) | Hits contados | Leitura |
|---|---:|---:|---|
| Neutro 1/2/3, cima, frente, baixo | 8/8/12/10/12/18 | 1 cada | Um corte, um hit — legível |
| Slot 1 Corte Giratório | 16 | **4** (4×4) | O giro morde várias vezes |
| Slot 2 Investida Aprimorada | 20 | **2** (2×10) | Atravessa cortando |
| Slot 3 Projétil Vermelho | 22 | 1 | Um projétil, um impacto |
| Slot 4 Ultimate | 60 | **8** (8×7,5) | Sequência de aura, não um número só |

Efeito: hits contados/s sobem 45% (1,88 → 2,73) com **zero** mudança de dano,
HP ou tempo de luta. Sem isso, 200 hits exigiriam 106 s de contato; com isso,
73 s. Regras de contagem associadas: combo conta **por inimigo atingido**
(giro em 3 lacaios conta os ticks nos 3), mas **aura ganha por swing
acertado, não por inimigo** — senão arena densa enche a barra em segundos
**[PROPOSTA de regra, consequência do cálculo de aura do §7]**.

### 2.3 O que 200 e 300 hits realmente custam

Com 2,73 hits contados/s e 9,1 de dano/hit (escala E1):

- **200 hits** = 73 s de contato = 1.816 de dano (E1). A uptime de chefão de
  35%, é uma luta de **~209 s (3,5 min)**.
- **300 hits** = 110 s de contato = 2.724 de dano (E1) = luta de **~314 s
  (5,2 min)** a 35% de uptime.

Ou seja: 200–300 hits **é** uma luta final de 3,5–5 min, não um encontro
comum. Forçar isso na fatia vertical exigiria ou HP de ~1.800 no primeiro
chefão (luta de 3,5 min aprendendo o jogo — arrastada e punitiva) ou dano por
hit caindo a ~1/3 em combo longo (números murchando na tela — o oposto de
imersão). A curva por tier (§4) é a saída que preserva os dois pedidos do
autor: combo longo **e** luta que não arrasta.

## 3. Método: HP a partir de tempo de luta

Para cada tier fixa-se primeiro o **tempo de luta alvo** (jogador que já
aprendeu os padrões, Normal, usando Slots/Ultimate normalmente) e o
**uptime** esperado pela mobilidade do alvo. O HP sai da conta:

```
HP = tempo_alvo_s × uptime × 24,8 (DPS contato E1) × mult_dano × fator_armadura
hits_contados ≈ HP / (9,1 × mult_dano × fator_armadura)
```

`fator_armadura` < 1 só onde a ficha já prevê dano reduzido por trecho da
luta (crosta do Guardião da Lava 0,88; bloqueio frontal do Demônio do Abismo
0,95) — nesses trechos o hit conta, mas o dano entra reduzido, então o HP
absoluto é menor para o mesmo tempo/hits.

Sensibilidade (a incerteza mora no uptime, não no DPS): Guardião com 850 HP
dura 137 s a uptime 25% (primeiras tentativas), 93 s a 37% (aprendido),
76 s a 45% (dominado). Com os 650 atuais: 105/71/58 s — o chefão final da
fatia morre em pouco mais de 1 min para quem aprendeu, antes de a luta
“acontecer”. 850 é o ponto em que a luta aprendida encosta em 1,5 min e a de
aprendizado não passa de ~2,3 min.

**Regra de recalibragem pós-playtest [DECISÃO CALCULADA]:** medir uptime e
DPS reais por telemetria (§10) e corrigir só o HP:
`HP_novo = tempo_alvo × uptime_medido × DPS_medido × mult`. Nunca mexer HP e
dano do herói na mesma iteração.

## 4. Tempos de luta e hits por tier **[DECISÃO CALCULADA]**

### 4.1 Tabela de tiers

| Tier | Tempo de luta alvo (aprendido) | Uptime | Hits contados p/ matar | Contato |
|---|---:|---:|---:|---:|
| Lacaio comum | 2–4 s por inimigo em arena | ~60% | **3–5** | 1,1–1,8 s |
| Lacaio rápido/à distância | 2–3 s | ~60% | 2,5–3,5 | ~1 s |
| Lacaio suporte/controle | 4–7 s | ~55% | 6–8 | 2,2–2,9 s |
| Lacaio elite (tanque) | 8–14 s espalhados em janelas | ~50% | **11–15** | 4,0–5,5 s |
| Chefão comum (fases 10/20) | **95–115 s** | 37% | 94–118 | 35–43 s |
| Chefão humano (30/60/90/120) | **135–205 s** | 35–36% | 132–195 | 49–72 s |
| Anjo Caído (130) / Besta Primordial (140) | **210–215 s** | 34–35% | 195–205 | 71–75 s |
| Drácula (150, duas formas) | **235 s** (~110 + ~125) | 36% | ~231 | 85 s |
| Lúcifer (151, duas formas) | **265 s** (~120 + ~145) | 35% | ~253 (teto ~300 c/ trechos blindados/invocados) | 93 s |

Humanos têm uptime menor que chefões comuns do mesmo estágio porque duelam:
bloqueiam, recuam e punem ganância — a luta dura mais por leitura, não por
HP extra. Anjo (voo) e Demônio do Abismo (teleporte) têm o menor uptime
(34%); as janelas longas das fichas (preso no chão 3–4 s, postura quebrada
5–7 s) compensam em rajadas de 8–19 hits contados por janela.

### 4.2 Os 16 chefões, número a número

`mult` = multiplicador de dano do herói esperado naquela fase (§5).
HP arredondado a múltiplo de 50. Ultimate = 60 × mult (antes do upgrade do §7).

| Fase | Chefão | Alvo | Uptime | mult | HP antes → depois | Hits | Ultimate (% do HP) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 10 | Guardião da Floresta | 95 s | 37% | 1,00 | **650 → 850** | ~94 | 60 (7,1%) |
| 20 | Corpo Apodrecido do Pântano | 115 s | 37% | 1,12 | vazio → **1.200** | ~118 | 67 (5,6%) |
| 30 | Senhor da Floresta (humano) | 135 s | 36% | 1,25 | vazio → **1.500** | ~132 | 75 (5,0%) |
| 40 | Demônio da Miragem | 140 s | 37% | 1,40 | vazio → **1.800** | ~142 | 84 (4,7%) |
| 50 | Serpente do Deserto | 150 s | 37% | 1,55 | vazio → **2.150** | ~153 | 93 (4,3%) |
| 60 | Sultão das Areias (humano) | 165 s | 36% | 1,72 | vazio → **2.550** | ~163 | 103 (4,0%) |
| 70 | Gárgula Suprema | 165 s | 36% | 1,90 | vazio → **2.800** | ~162 | 114 (4,1%) |
| 80 | Cavaleiro Amaldiçoado | 175 s | 36% | 2,08 | vazio → **3.250** | ~172 | 125 (3,8%) |
| 90 | Senhor do Castelo (humano) | 185 s | 35% | 2,28 | vazio → **3.650** | ~176 | 137 (3,7%) |
| 100 | Guardião da Lava | 185 s | 35% | 2,50 | vazio → **3.550** | ~178 | 150 (4,2%) |
| 110 | Demônio do Abismo | 190 s | 34% | 2,68 | vazio → **4.050** | ~175 | 161 (4,0%) |
| 120 | Senhor do Submundo (humano) | 205 s | 35% | 2,88 | vazio → **5.100** | ~195 | 173 (3,4%) |
| 130 | Anjo Caído | 210 s | 34% | 3,08 | vazio → **5.450** | ~195 | 185 (3,4%) |
| 140 | Besta Primordial | 215 s | 35% | 3,28 | vazio → **6.100** | ~205 | 197 (3,2%) |
| 150 | Drácula (2 formas) | 235 s | 36% | 3,50 | vazio → **7.350** (3.400 + 3.950) | ~231 | 210 (2,9%) |
| 151 | Lúcifer (2 formas) | 265 s | 35% | 3,65 | vazio → **8.400** (3.800 humana + 4.600 demônio) | ~253 | 219 (2,6%) |

Verificações de sanidade: nenhum Ultimate passa de 7,1% do HP do chefão, logo
nenhum pula um segmento de fase da luta (o menor segmento é 30%, entre os
limiares 65/35%); a forma final do Lúcifer sozinha (~139 hits, ~145 s) já é
uma luta de chefão humano tardio, e a transição aos 50% não zera o esforço —
o combo pode atravessar a transição se o timer pausar nela (§6.2, proposta).

### 4.3 Lacaios: o que já está certo e as faixas por estágio

HP atuais da fatia convertidos em hits (dano/hit contado 9,1): Raiz 20 ≈ 2,2;
Sapo 24 ≈ 2,6; Névoa 28 ≈ 3,1; Galho 32 ≈ 3,5; Inseto-Carne (pool) 40 ≈ 4,4;
Espírito 56 ≈ 6,2; Cascudo 110 ≈ 12,1. **Todos dentro das faixas do §4.1 —
nenhum muda [DECISÃO CALCULADA].** Somando o pool de HP das ondas atuais
(`fase_ondas.csv`), o teto teórico de combo por fase da fatia é: fase 1 ≈ 20
hits, fase 5 ≈ 50, fases 8–9 ≈ 70 — e isso encadeando a fase inteira sem
quebra, o que travessia entre arenas normalmente impede. Marcos da fatia
devem ser 10/25/50 no caminho e 100 no Guardião (+invocados); 200 é meta de
Estágio 4–5.

Para os estágios seguintes, HP de lacaio = hits da faixa × 9,1 × mult do
meio do estágio. Faixas prontas para preencher quando o arquétipo de cada um
dos 36 lacaios pendentes for definido (não inventar arquétipo aqui):

| Estágio | mult (meio) | Comum 3–5 hits | Suporte 6–8 hits | Elite 11–15 hits |
|---|---:|---:|---:|---:|
| 1 | 1,00 | 27–45 (atuais 20–40 ✔) | 54–73 (56 ✔) | 100–136 (110 ✔) |
| 2 | 1,55 | 42–70 | 84–113 | 155–211 |
| 3 | 2,10 | 57–95 | 114–153 | 210–286 |
| 4 | 2,70 | 74–123 | 147–196 | 270–368 |
| 5 | 3,35 | 91–152 | 183–243 | 335–456 |

Musgo-Corpo (tanque lento, estreia 11–30, mult ~1,1): **130 HP** (~13 hits).
Cobra da Floresta (emboscada, mult ~1,1): **40 HP** (~4 hits).

## 5. Progressão do herói **[DECISÃO CALCULADA nas razões; mecanismo é PROPOSTA]**

Sem progressão, ou o herói de 100 HP morre de um golpe tardio, ou o dano
inimigo fica congelado e o Estágio 5 não impõe nada. As razões que mantêm a
luta imersiva do início ao fim:

- **Dano do herói:** mult 1,00 (fase 10) → 3,65 (fase 151), interpolado por
  fase entre os marcos da tabela §4.2 (~+13% a cada chefão, sem saltos).
- **HP do herói:** 100 → 260 nos mesmos marcos (100/108/118/128/140/152/165/
  178/192/205/215/228/240/248/255/260 nas fases 10–151 da tabela).
- **Dano inimigo como % do HP do herói da época** (é isso que o jogador
  sente, não o número absoluto): lacaio comum ~7%, pesado de elite ~16%,
  chefão leve ~11%, chefão pesado telegrafado ~20%, golpe-assinatura no
  máximo **25%** — ninguém morre de um golpe a partir de HP cheio, e são
  sempre ≥4 golpes pesados para cair. Conferência com o presente: Galho 8 =
  8% ✔, Cascudo 16 = 16% ✔, Guardião 16 = 16% ✔ (pesado de primeiro chefão,
  abaixo do teto de 20% — correto para ensinar). No Lúcifer (herói 260):
  leve ~29, pesado ~52, assinatura ~65.
- **Poção menor = 35% do HP máximo** (35 no início, como hoje; ~91 no fim) e
  **maior = 70%** **[PROPOSTA para a maior; a razão da menor é decisão]**.
  Poção de valor fixo viraria troco no Estágio 5.

Modelo de dano recebido (para dimensionar bolsa): chefão ataca a cada ~4 s
(~3,5 s no Lúcifer). Guardião, 95 s aprendidos: ~24 ataques, acertando 15%
no jogador em aprendizado = ~3,6 golpes × ~14 = ~50 de dano contra um pool de
100 + 2 poções (70) = 170. Lúcifer, 265 s: ~76 ataques, 12% de acerto =
~9 golpes × ~40 médios = ~364 contra pool de 260 + 3 poções (~273) = 533.
Margem de ~1,5× no fim, ~3× no início — a curva de exigência sobe sem virar
parede. Daí: **mínimo de poções no checkpoint de chefão = 2 até a fase 120,
3 de 130 em diante; bolsa cresce 2 → 3 (Estágio 2) → 4 (Estágio 4)**
**[PROPOSTA de bolsa; mínimos derivados do modelo]**.

O mecanismo que entrega mult/HP (fragmentos da Blood Song por chefão,
equipamento, nível) continua decisão de sistema do autor — o cálculo só
trava **quanto** cada marco precisa valer para as lutas fecharem. Outros
heróis devem caber no mesmo envelope de DPS de contato ±8% (Borin: swings
~25% mais lentos e ~30% mais dano por hit contam menos hits por luta;
Calenor o inverso) **[PROPOSTA de envelope; kits ainda não definidos]**.

## 6. Combo, janelas de punição e slow-mo

### 6.1 Janela de 1,6 s fixa; decay rejeitado **[DECISÃO CALCULADA]**

A cadência real da rotação mista é 1,88 swings/s (swing médio 0,53 s com
hitstop). O decay do lab (janela caindo a 0,45–0,55 s em combos de 200–300)
exigiria acertar a cada ~0,5 s **sem parar** — impossível contra chefão que
telegrafa, voa ou teleporta, e transformaria variação de golpes (baixo
0,65 s, cima 0,50 s) em punição. O simulador sustentou 300 hits a ~0,30 s/hit
porque lá não há chefão. Fica a janela canônica fixa de 1,6 s, que comporta
~3 swings ou ~4,4 hits contados contínuos e, principalmente, um
reposicionamento/esquiva entre janelas. Variação se recompensa com aura e
dano localizado (§8), não encolhendo a janela. Bônus de marco **[PROPOSTA]**:
+5/+10/+15 de aura ao cruzar 25/50/100 hits, uma vez por combo — alimenta o
Ultimate no clímax sem virar farm.

### 6.2 Regra de ponte entre janelas **[DECISÃO CALCULADA como requisito de design]**

Para combo de chefão existir, o chefão nunca pode ficar **intocável por mais
de 1,4 s** seguidos (margem sob a janela de 1,6 s), exceto em transição de
forma/fase da luta — e aí o timer do combo **pausa** **[PROPOSTA]**, porque
punir o jogador por cutscene de transição quebra a imersão que o autor
pediu. Na prática cada ciclo de chefão precisa de um destes: janela de
punição (1,4–1,8 s leve; 3–7 s postura/placa/preso), invocados para bater,
projétil do Slot 3 alcançando, ou golpe arriscado durante a telegrafia.
Janela leve de 1,4 s comporta um NNN completo (1,09 s + hitstops ≈ 1,22 s)
ou baixo + neutro; janela de 3 s ≈ 8 hits contados; de 7 s ≈ 19.

### 6.3 Slow-mo **[PROPOSTA calibrada pelo cálculo]**

Gatilhos: esquiva perfeita (esquiva iniciada ≤0,12 s antes do impacto, dentro
dos 0,22 s de invulnerabilidade) e quebra de postura/placa. Valores:
**0,8 s reais, mundo a 0,30×, herói a 1,0×, cooldown interno de 4 s**, timer
de combo correndo em tempo real. A conta: em 0,8 s o herói encaixa 2 neutros
(0,64 s) ou 1 esmagamento (0,65 s) — é exatamente a ponte que mantém o combo
e converte leitura em punição; o inimigo anda só 0,24 s do próprio tempo.
Com chefão atacando a cada ~4 s e esquiva perfeita em ~1/3 dos ataques, o
slow-mo aparece ~1×/12 s (6–7% do tempo) — especial, não rotina. Quebra de
postura: 1,0 s, mesmo fator. Slow-mo **não** pausa o timer do combo (pausar
inflaria o contador sem risco) e não gera aura extra.

## 7. Slots, Ultimate e aura na conta

- **Slots 1–3** já estão na rotação simulada; juntos respondem por ~15% do
  DPS de contato. Cooldowns/custos canônicos (6 s/0, 8 s/0, 10 s/15) ficam.
- **Aura:** com +3/+4 por swing e Slot 3 comendo 15 a cada 10 s, o Ultimate
  sai a cada ~29 s de contato (~80 s reais em chefão): 1–2× no Guardião,
  ~3× no Lúcifer. Ele é **ferramenta de janela recorrente**, não botão de
  fim de luta — e o dano atual (60 × mult) combina com isso no início
  (7,1% do Guardião) mas murcha no fim (2,6% do Lúcifer), porque o HP em
  hits cresce e o Ultimate não. Correção **[PROPOSTA de mecanismo, teto é
  DECISÃO CALCULADA]**: dano do Ultimate ganha fator de upgrade 1,0 (E1) →
  1,8 (E5), com **teto duro de 8% do HP do chefão** — no Lúcifer, ~394 de
  dano (4,7%), ainda longe de pular segmento de luta. Os 8 ticks fazem o
  Ultimate **alimentar** o combo em vez de interrompê-lo.
- **Poções:** §5. Uso em 0,7 s interrompível só por dano pesado fica; beber
  dentro da janela de punição compete com ~2 hits de combo — escolha real,
  não pausa grátis. Entre as formas de Drácula/Lúcifer, repor 1 poção menor
  **[PROPOSTA]** em vez de checkpoint completo: mantém tensão sem exigir
  luta perfeita de 4,5 min.

## 8. Dano localizado legível e gravidade Castlevania

**Dano localizado [PROPOSTA de leitura sobre decisão de hits]:** estados de
ferida por limiar de HP do alvo — íntegro >70%, ferido 70–40%, mutilado
40–15%, colapsando <15% — desenhados no corpo (placas rachando, luz vazando,
osso exposto, como já pedem as fichas 100–140), para o jogador ler progresso
sem olhar a barra. Ponto fraco exposto (núcleo, placa quebrada, costas do
Demônio do Abismo) recebe **×1,5**; se ~15% dos hits de um jogador bom forem
em ponto fraco, o DPS sobe ~7% — dentro da banda de habilidade de ±15% que o
HP alvo já tolera (jogador excelente mata ~13% mais rápido; não se compensa
inflando HP, senão o jogador mediano paga a conta). Números de dano na tela:
agregados **por swing**, não por tick (8 números do Ultimate viram 1), cor por
tipo de golpe. Nível de sangue continua decisão do autor em aberto.

**Gravidade [valores canônicos do motor mantidos; conferência]:** subida
−36 m/s², descida −52 m/s², apex hang 0,75, jump cut 0,45, coyote 83 ms,
buffer 100 ms. Pulo de 2,4 m: velocidade inicial √(2·36·2,4) ≈ 13,1 m/s,
subida 0,37 s (bate com os 0,38 s do CSV), descida √(2·2,4/52) ≈ 0,30 s,
tempo de ar total ~0,67 s — cabem 2 golpes aéreos por pulo (0,32+0,32 s) e o
terceiro com double jump/lançador, que é onde o juggle nasce. A descida mais
rápida que a subida é o “peso” Castlevania: o herói cai com decisão, e a
janela de combo de 1,6 s cobre pouso + reposicionamento sem quebrar.
Complementos **[PROPOSTA]**: lag de pouso de 0,08 s cancelável em
esquiva/neutro (pouso seco sem travar), e gravidade do inimigo lançado a
~0,55× da descida do herói para o juggle render 3–4 hits aéreos antes de
cair — sem isso o lançador (cima) não sustenta combo aéreo e vira golpe
decorativo. Sem dano de queda em arena de chefão.

## 9. O que muda nos CSVs, se aprovado

Base: `migracao-csv/dados/`. Nada aqui foi aplicado ainda.

### 9.1 `chefoes.csv` — coluna `hp_max` (e `limiares_fase`)

| id | hp_max antes → depois | limiares_fase antes → depois |
|---|---|---|
| guardiao_da_floresta | 650 → **850** | 0.65\|0.35 (mantém) |
| corpo_apodrecido_do_pantano | vazio → **1200** | vazio → 0.65\|0.35 |
| senhor_da_floresta | vazio → **1500** | vazio → 0.65\|0.35 |
| demonio_da_miragem | vazio → **1800** | vazio → 0.65\|0.35 |
| serpente_do_deserto | vazio → **2150** | vazio → 0.65\|0.35 |
| sultao_das_areias | vazio → **2550** | vazio → 0.65\|0.35 |
| gargula_suprema | vazio → **2800** | vazio → 0.65\|0.35 |
| cavaleiro_amaldicoado | vazio → **3250** | vazio → 0.65\|0.35 |
| senhor_do_castelo | vazio → **3650** | vazio → 0.65\|0.35 |
| guardiao_da_lava | vazio → **3550** | vazio → 0.65\|0.35 |
| demonio_do_abismo | vazio → **4050** | vazio → 0.65\|0.35 |
| senhor_do_submundo | vazio → **5100** | vazio → 0.65\|0.35 |
| anjo_caido | vazio → **5450** | vazio → 0.65\|0.35 |
| besta_primordial | vazio → **6100** | vazio → 0.65\|0.35 |
| dracula | vazio → **7350** | 0.5 (mantém; formas 3400+3950 na `nota`) |
| lucifer | vazio → **8400** | 0.5 (mantém; formas 3800+4600 na `nota`) |

Invocações já fichadas (100–140): `guardiao_da_lava` →
`invocacao_inimigo_id=diabrete_de_lava, 2, 4, janela 1.8`;
`demonio_do_abismo` → `sussurro_do_abismo, 2, 4, 1.8`;
`anjo_caido` → `espirito_caido, 2, 4, 1.8`; `besta_primordial` mantém vazio
(luta sozinha, proposta da ficha). Demais chefões: invocação continua vazia
até a ficha existir. `status` continua `pendente` onde a ficha não existe —
HP fechado não torna chefão completo. Acrescentar à `nota` de cada um:
tempo alvo, uptime e hits da tabela §4.2.

### 9.2 `inimigos.csv` — só duas linhas

| id | hp_max antes → depois | nota |
|---|---|---|
| musgo_corpo | vazio → **130** | tanque E1 tardio, ~13 hits |
| cobra_da_floresta | vazio → **40** | emboscada, ~4 hits |

Os 7 da fatia e os 36 pendentes **não mudam agora**; os pendentes recebem HP
da tabela de faixas §4.3 quando o arquétipo for definido.

### 9.3 `ataques.csv` — duas colunas novas **[PROPOSTA de esquema]**

Nova coluna `hits_contados` (após `dano`) e `hitstop_ms`:

| id | hits_contados | hitstop_ms |
|---|---:|---:|
| alaric_neutro_1 / alaric_neutro_2 | 1 | 35 |
| alaric_neutro_3 / alaric_cima_lancador / alaric_frente_investida | 1 | 60 |
| alaric_baixo_esmagamento | 1 | 90 |
| alaric_slot_1_corte_giratorio | **4** | 90 |
| alaric_slot_2_investida_aprimorada | **2** | 90 |
| alaric_slot_3_projetil_vermelho | 1 | 60 |
| alaric_slot_4_ultimate | **8** | 140 |
| ataques de inimigo/chefão | 1 (cura: 0) | vazio por ora |

`dano`, `tempo_total_s`, cooldowns e custos: **inalterados em todas as
linhas**. Esquema novo exige atualizar `ferramentas/esquemas.py` e
`validar_pacote.py` junto (senão o validador reprova o certo).

### 9.4 `herois.csv` e novo `progressao.csv` **[PROPOSTA de esquema]**

- `herois.csv` (alaric): `pocao_cura_menor_hp` 35 mantém; novas colunas
  `pocao_cura_menor_pct=0.35`, `pocao_cura_maior_pct=0.70`.
  `janela_combo_s=1.6` mantém — registrar na `nota` que decay foi rejeitado
  por este cálculo.
- Novo `dados/progressao.csv` com marcos por fase de chefão:
  `fase,dano_mult,hp_max_heroi,pocao_cura_menor_hp,pocoes_minimas_chefao` =
  (10, 1.00, 100, 35, 2), (20, 1.12, 108, 38, 2), (30, 1.25, 118, 41, 2),
  (40, 1.40, 128, 45, 2), (50, 1.55, 140, 49, 2), (60, 1.72, 152, 53, 2),
  (70, 1.90, 165, 58, 2), (80, 2.08, 178, 62, 2), (90, 2.28, 192, 67, 2),
  (100, 2.50, 205, 72, 2), (110, 2.68, 215, 75, 2), (120, 2.88, 228, 80, 2),
  (130, 3.08, 240, 84, 3), (140, 3.28, 248, 87, 3), (150, 3.50, 255, 89, 3),
  (151, 3.65, 260, 91, 3). Entre marcos, interpolar linearmente por fase.

### 9.5 `fases.csv` — uma linha

Fase 10: `duracao_alvo_min_s` 180 → **120**, `duracao_alvo_max_s` 300 →
**210** (entrada + luta de 95 s aprendida / até ~140 s aprendendo). Fases
1–9 inalteradas. `fase_ondas.csv`: nenhuma mudança.

## 10. Como validar no playtest (critérios desta frente)

Telemetria mínima por luta de chefão: duração, hits contados, maior combo,
uptime medido (tempo com hit nos últimos 0,6 s ÷ duração), Ultimates usados,
poções usadas, dano recebido por fonte. Passa se, na mediana de quem já
venceu uma vez: duração dentro de ±20% do alvo da §4.2; uptime entre 30–45%;
maior combo ≥60% dos hits da luta no Guardião e ≥150 nas lutas de 130+;
nenhuma morte por golpe único a partir de HP cheio; Ultimate nunca pulando
segmento de fase. Fora da banda, ajustar **só HP** pela fórmula do §3 e
retestar o trecho — não mexer dano, janela e HP ao mesmo tempo.

## 11. Riscos e limites do cálculo

- O uptime de 34–37% é a hipótese central e ainda não foi medido em jogo; se
  o Guardião real render uptime aprendido de 28%, o HP certo para 95 s cai
  para ~660 — perto do atual. Por isso o HP de 850 entra como decisão
  calculada **com banda de recalibragem**, e o portão da fatia vertical
  continua valendo antes de escalar os outros 15.
- A rotação simulada é de jogador competente usando tudo; jogador que só usa
  NNN tem DPS 25,7 sem hitstop (~23 com) e mata ~8% mais devagar — aceitável,
  e os Slots continuam atraentes sem serem obrigatórios.
- Kits dos outros 4 heróis, arquétipos dos 36 lacaios pendentes e fichas de
  11 chefões não existem; as faixas/envelopes aqui são o molde para
  preenchê-los sem refazer a conta.
- Dano localizado ×1,5 e bônus de marco de aura são propostas que deslocam
  o DPS em até ~+7%; se entrarem, medir antes de recalibrar HP.

## Apêndice A — Script de simulação (reproduzível)

Rodado em 2026-12-24; saída resumida nas §2–4. Valores de entrada são os dos
CSVs atuais citados na §2.1.

```python
basicos=[("neutro1",8,.32,3,1,.035),("neutro2",8,.32,3,1,.035),
         ("neutro3",12,.45,3,1,.060),("frente",12,.45,4,1,.060),
         ("neutro1",8,.32,3,1,.035),("neutro2",8,.32,3,1,.035),
         ("neutro3",12,.45,3,1,.060),("baixo",18,.65,4,1,.090),
         ("cima",10,.50,4,1,.060)]          # nome,dano,tempo,aura,hits,hitstop
slots=[("slot1",16,.60,0,4,6,0,.090),("slot2",20,.55,0,2,8,0,.090),
       ("slot3",22,.55,0,1,10,15,.060)]     # + cooldown, custo aura
ult=("ult",60,1.60,0,8,0,100,.140)

def sim(T=600,multi=True):
    t=dmg=hits=sw=aura=ults=0.0; cd={s[0]:0 for s in slots}; i=0
    while t<T:
        if aura>=100:
            n,d,dt,g,h,c,hs=ult[0],ult[1],ult[2],0,ult[4],100,ult[7]
            aura-=100; ults+=1
        else:
            cand=[s for s in slots if t>=cd[s[0]] and aura>=s[6]]
            if cand:
                n,d,dt,g,h,cdur,c,hs=cand[0]; cd[n]=t+cdur; aura-=c
            else:
                n,d,dt,g,h,hs=basicos[i%9]; i+=1; aura+=g
        t+=dt+hs; dmg+=d; hits+=h if multi else 1; sw+=1
    return dmg/t,hits/t,sw/t,dmg/hits,t/ults
# sim() -> DPS 24.8, hits/s 2.73, swings/s 1.88, dano/hit 9.1, ult a cada 29s
# HP chefao = tempo_alvo * uptime * 24.8 * mult * fator_armadura (tabela 4.2)
```
