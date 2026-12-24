# Blood Song — Auditoria da demonstração do motor: `games/umbra_descent/` (issue nº 1)

> Frente 1 — auditar a demonstração do motor, 2026-12-24.
>
> **Correção de enquadramento do autor (2026-12-24, 14:54 -03):** no
> Antigravity não foi feita nenhuma correção ou incremento de história ou
> personagens do Blood Song; a única coisa feita lá foi a **criação do
> motor Umbra25D**, pensado para um jogo 2D com visuais em 3D (2.5D).
> Portanto `games/umbra_descent/` é **demonstração/prova do motor**, não
> retorno do jogo, não GDD/demo do Blood Song reprovado contra o cânone.
> A auditoria abaixo permanece útil como inventário do que a demonstração
> prova e do que a **implementação do Blood Song ainda precisa construir
> sobre o motor**; onde o texto original dizia "diverge/falta/correção",
> leia-se "a demonstração não contém / a implementação precisa construir".
> Objeto auditado: `Blvckbirdie/umbra25d`, `games/umbra_descent/`
> (3 headers, 4 `.cpp`, 1 teste; 5.177 linhas), no commit
> `044e40db867ac6a859773badbcc65898e397c8a8` — confirmado como HEAD remoto
> via leitura do GitHub nesta auditoria; o clone local auditado está nesse
> mesmo commit. Checklist: C-01…C-16 de `retomada/04-level-qa.md` §d.2.
> Cânone: o travado pelo autor (151 fases/5 estágios, 5 heróis de nomes
> reais, 45 lacaios, 16 chefões, 10 cenários, Umbra25D v1.1.0, PC+mobile,
> gótico à mão/Demon Slayer/dark cartoon, fatia vertical 1–10 com Alaric e
> portão antes de escalar) + mapa da fatia, valores canônicos e o cálculo
> hits×HP de `calculo-hits-hp.md` (PR #13: poção +35% HP).
> Método: auditoria estática com evidência `arquivo:linha` (caminhos
> relativos a `games/umbra_descent/`, salvo indicação). **Nada foi compilado
> nem jogado nesta rodada**; onde o item exige medição em jogo, o veredito é
> "falta (sem evidência)", nunca "bate por declaração".
>
> **Veredito da rodada: demonstração do motor auditada; implementação do
> Blood Song ainda por fazer.** A demonstração prova peças do motor
> (casca numérica 151/5/10/16, combate/slow-mo/renderer dark cartoon como
> referência), mas não contém o conteúdo do jogo: heróis nomeados, 45
> lacaios, fatia 1–10, direcionais/slots/Ultimate/poção, dados CSV,
> hits×HP, flipbook e mobile são trabalho de implementação sobre o
> Umbra25D, a partir do pacote do Symphony-of-Blood e respeitando o portão
> da fatia vertical. Nada aqui é "demo reprovada": não houve entrega de
> jogo para aprovar ou devolver.

## Resumo por item

| Item | Veredito | Em uma linha |
|---|---|---|
| C-01 Estrutura/cânone | **Diverge** | 151/5/10/16 e fases dos chefões batem; 45 lacaios e 5 heróis não existem; 8 chefões com nome inventado |
| C-02 Escopo honesto | **Diverge** | Apresenta 151 fases como campanha jogável (arena única repetida) e pula o portão da fatia |
| C-03 Fatia 1–10/Alaric | **Falta** | Sem Alaric, sem mapa de estreia, sem os 7 lacaios da fatia |
| C-04 Guardião 65/35% | **Falta** | Chefão da fase 10 é outro personagem, forma única, sem limiares nem invocação |
| C-05 Nomes/IDs | **Diverge** | Zero Libras/Godot (bate); nomes inventados e "8 chefões" no help/dump/CMake (diverge) |
| C-06 Direcionais/Slots | **Falta** | Cadeia fixa de 7 golpes; sem direcionais, Slots 1–3, Ultimate, desbloqueios ou poção |
| C-07 Janela de combo | **Diverge** | 2,5 s (300 ticks) contra 1,6 s canônicos (192 ticks) |
| C-08 Combo longo | **Diverge** | 200+ só por multi-pulse inflado e alvo de teste com 6.000 HP; finais pedem ~619/~759 hits |
| C-09 Slow-mo | **Diverge** (parcial) | Existe (0,75 s, 0,22×); sem cooldown, pausa o timer do combo e dá +15% de dano inventado |
| C-10 Dano localizado/gravidade | **Diverge** (parcial) | Só flash genérico; gravidade −34/−48, coyote 100 ms, telegrafia 167–250 ms (< 0,45 s) |
| C-11 Números via CSV | **Falta** | Tudo hardcoded em C++; nenhum CSV/JSON consumido |
| C-12 Fases 1–9 jogáveis | **Falta** | Arena única de ondas; sem travessia, checkpoints ou recompensas |
| C-13 Duração medida | **Falta** | Sem medição; estruturalmente é arena de ~1 min, não fase de 3–5 min |
| C-14 Build/ctest | **Falta** (não verificado) | Não compilado nesta rodada; testes existentes codificam as divergências |
| C-15 60 fps/mobile | **Falta** | Sem mobile/toque; sem medição de fps; default 960×540 |
| C-16 Arte aprovada | **Diverge** | Sprites procedurais 64×96 + caçador glTF 3D + pós-processo; zero flipbook à mão |

Leitura da tabela: "diverge/falta" = a demonstração do motor não contém
aquele item do jogo; é a lista do que a implementação do Blood Song
precisa construir sobre o motor. Créditos parciais registram o que a
demonstração já prova e pode ser reaproveitado como referência.

---

## C-01 — 151 fases / 5 estágios / 16 chefões / 45 lacaios / 10 cenários / 5 heróis — **DIVERGE** (bloqueante)

**Bate:** `kTotalPhases=151`, `kStageCount=5`, `kBiomeCount=10`
(`include/descent/CampaignData.hpp:12-14`); `kBossCount=16` e chefões nas
fases 10,20,…,150,151 (`CampaignData.hpp:44-63`;
`src/CampaignData.cpp:97-131`); humanos em 30/60/90/120 com nome certo
(Senhor da Floresta, Sultão das Areias, Senhor do Castelo, Senhor do
Submundo — `src/CampaignData.cpp:518,587,656,725`); Anjo Caído 130 e Besta
Primordial 140 certos; Drácula 150 e Lúcifer 151 com `form_count=2`
(`src/CampaignData.cpp:801,833`) e transição de forma implementada
(`src/HunterCombat.cpp:553-586`); Seraphina ausente (busca textual: 0).

**Diverge/falta:**
- **45 lacaios não existem.** Há 3 arquétipos genéricos para o jogo inteiro
  — "Espectro Sombrio", "Cavaleiro das Cinzas", "Ceifador do Abismo"
  (`src/HunterCombat.cpp:338-342`), sorteados por `(i+wave)%3`
  (`src/HunterCombat.cpp:354`). Nenhum dos 45 nomes canônicos aparece
  (busca por Galho-Vivo/Sapo/Névoa-Espectral/Raiz/Inseto-Carne/Cascudo/
  Musgo/Cobra: 0 ocorrências).
- **5 heróis não existem.** Busca por Alaric/Roderick/Morgana/Calenor/Borin:
  0 ocorrências. O jogador é um "hunter" genérico (`HunterState`,
  `include/descent/HunterCombat.hpp:77-122`), sem nome, sem aura vermelha
  declarada, sem os outros 4 heróis nem seleção.
- **8 dos 16 chefões têm nome inventado** (detalhe em C-05), incluindo os
  das fases 100/110: "Demônio do Magma" e "Cavaleiro das Cinzas" em vez de
  **Guardião da Lava** e **Demônio do Abismo**
  (`src/CampaignData.cpp:679,702`).
- Formas finais sem a semântica canônica: Lúcifer forma 1 "Estrela da Manhã
  Caída" → forma 2 "Soberano do Abismo" (`src/CampaignData.cpp:833-858`),
  sem declarar humana → demônio; Drácula "Lorde das Trevas" → "Monarca
  Carmesim" (`src/CampaignData.cpp:801-824`).
- Relíquias inventadas fora do cânone (DoubleJump fase 8, ShadowTimeDodge
  38, ThousandEdgeFlurry 68, AbyssalStep 98, CrimsonResonance 125 —
  `src/CampaignData.cpp:80-95`) e, pior, **todas já desbloqueadas por
  padrão**: `unlocked_relics = RelicBit::All`
  (`include/descent/HunterCombat.hpp:115,160`; `src/main.cpp:341,414`).

**A construir na implementação:** manter a casca 151/5/10/16 e as fases; trocar
os dados pelo cânone (tabela em C-05 e §Correções), criar os 45 lacaios
como dado (9/estágio) e os 5 heróis como dado (Alaric jogável na fatia;
demais declarados, entrada conforme narrativa aprovada). Remover relíquias
inventadas ou marcá-las placeholder fora do caminho do jogador; nada
desbloqueado por padrão além do que a fatia manda.

## C-02 — Escopo honesto / portão da fatia — **DIVERGE** (bloqueante)

A demonstração se apresenta como campanha completa jogável: título "Umbra:
Descida ao Abismo — CAMPANHA OFICIAL" (`src/main.cpp:121`), `--phase=1..151`
livre, Boss Rush entre os 16 (`src/HunterCombat.cpp:434-445`) e avanço
automático de fase ao limpar a arena (`src/main.cpp:507-516`). Mas as 151
"fases" são a **mesma arena** (chão + 3 plataformas,
`src/HunterCombat.cpp:266-286`) com ondas dos mesmos 3 arquétipos e
iluminação interpolada por fórmula (`src/CampaignData.cpp:416-467`): dado
estrutural apresentado como conteúdo desenhado — o que, numa implementação do jogo, C-02 proibiria. Como demonstração do
motor, a escala serve de prova; a implementação do Blood Song, porém,
deve começar pela fatia vertical 1–10 e respeitar o portão antes de
escalar para as 151 fases.

**A construir na implementação:** rebaixar a apresentação a protótipo/referência; o entregável
seguinte é só a fatia 1–10 com Alaric. Boss Rush e fases 11–151 ficam atrás
do portão (playtest aceito pelo autor), declarados placeholder estrutural.

## C-03 — Fatia 1–10 com Alaric, estreia um lacaio por fase — **FALTA** (bloqueante)

Nada do mapa canônico existe: fase 1 Galho-Vivo, 2 Sapo-Gigante Venenoso,
3 Névoa-Espectral, 4 Raiz-Subterrânea, 5 Inseto-Carne (Slot 1), 6 Espírito
da Árvore Morta (Slot 2), 7 Cascudo Apodrecido (Slot 3), Guardião da
Floresta na 10. As fases 1–10 são geradas pela fórmula genérica de
`build_phase_spec` (tipo por `phase%5/%7/%3`, orçamento por estágio —
`src/CampaignData.cpp:443-464`) e povoadas pelos 3 arquétipos de
`spawn_wave` (`src/HunterCombat.cpp:335-389`), que aparecem todos já na
fase 1. Musgo-Corpo/Cobra estão ausentes só porque **todos** os lacaios
estão ausentes. Comportamentos canônicos (Sapo cospe e salta, não voa; Raiz
agarra, não explode; Inseto é enxame; Espírito é suporte) não têm onde
morar: a IA é uma só para todos (perseguir → telegrafar → investir,
`src/HunterCombat.cpp:626-764`).

**A construir na implementação:** implementar a fatia como dado + comportamento por lacaio
conforme o mapa acima (HP: Galho 32, Sapo 24, Névoa 28, Raiz 20,
Inseto-Carne 40 pool, Espírito 56, Cascudo 110 — cálculo hits×HP §4.3),
estreia um por fase, nenhum antes da sua fase, Musgo-Corpo (130 HP) e
Cobra da Floresta (40 HP) só nas 11–30.

## C-04 — Guardião da Floresta: 65/35%, invoca Galho-Vivo ≤2/≤4, janela 1,8 s — **FALTA** (bloqueante)

O chefão da fase 10 é "Espreitador dos Espinhos" (forma "Fera de Casca
Sombria", 620 HP, forma única — `src/CampaignData.cpp:472-494`). Não há
limiares de vida, fases de luta, invocação de nenhum tipo (busca por
summon/invoc: 0), janela pós-invocação nem comportamento próprio: chefão
usa a mesma IA de lacaio com números maiores. Único subitem que bate, por
ausência: sem fraqueza a fogo (não há sistema de fraqueza). Dano de contato
passivo: não há; o golpe do chefão é 11 de dano
(`src/CampaignData.cpp:486`) contra os 16 canônicos do Guardião.

**A construir na implementação:** Guardião da Floresta na fase 10, **850 HP** (decisão calculada
hits×HP; ~94 hits contados), limiares 65/35%, invocação de Galho-Vivo só na
fase B da luta, ≤2 ativos e ≤4 no total, janela pós-invocação de 1,8 s, sem
fraqueza a fogo, golpe pesado 16.

## C-05 — Nomes/IDs novos, zero resíduo Godot, Umbra25D — **DIVERGE** (bloqueante)

**Bate:** zero Libras/Lobo/Corvo/Druida/Ogro/Vulto e zero
Godot/`.tscn`/GDScript em todo `games/umbra_descent/` (busca textual: 0);
roda sobre o Umbra25D (linka `umbra::engine`, `CMakeLists.txt:179-185` do
repo do motor).

**Diverge:**
- 8 chefões com nome exibido inventado: fase 10 "Espreitador dos Espinhos"
  (≠ Guardião da Floresta), 20 "Hidra do Pântano" (≠ Corpo Apodrecido do
  Pântano), 40 "Espectro da Miragem" (≠ Demônio da Miragem), 50 "Colosso de
  Areia" (≠ Serpente do Deserto), 70 "Gárgula Alfa" (≠ Gárgula Suprema), 80
  "Carrasco das Tochas" (≠ Cavaleiro Amaldiçoado), 100 "Demônio do Magma"
  (≠ Guardião da Lava), 110 "Cavaleiro das Cinzas" (≠ Demônio do Abismo) —
  `src/CampaignData.cpp:472-747`. Os IDs internos em inglês
  (BriarStalker…AshKnight, `CampaignData.hpp:46-63`) também não casam com
  os IDs canônicos dos CSV.
- **"8 chefões"** no texto que o jogador/operador lê, contra os 16 do
  código: `src/main.cpp:110,117,138` e comentário do build
  (`CMakeLists.txt:168` do motor: "8 bosses"). É o resíduo do ditado "oito
  chefes", que não muda o cânone.
- Versão divergente: help anuncia "Umbra25D v1.1.1" (`src/main.cpp:107`) e
  `CMakeLists.txt:4` declara 1.1.1, contra cânone/changelog v1.1.0
  (`CHANGELOG.md:9`). Decisão do autor: ou o cânone sobe para 1.1.1 com
  entrada no changelog, ou o CMake volta a 1.1.0. Não corrigir em silêncio.
- Título do jogo trocado ("Umbra: Descida ao Abismo", `src/main.cpp:107,121`)
  em vez de Blood Song.

**A construir na implementação:** renomear os 8 chefões e IDs para o cânone, "8" → "16" nos 4
lugares, título Blood Song, e registrar a decisão de versão.

## C-06 — Direcionais N-N-N/cima/frente/baixo + Slots 1–4, custos e desbloqueios — **FALTA** (bloqueante)

O combate é uma **cadeia fixa de 7 golpes** no mesmo botão
(`combo_table`, `src/HunterCombat.cpp:113-224`; avanço `(step+1)%7`,
`src/HunterCombat.cpp:920-922`) + golpe aéreo + "Furia do Tempo Sombrio".
Não há entrada direcional (o `HunterInput` só tem mover/pular/atacar/
esquivar/especial — `include/descent/HunterCombat.hpp:66-73`; no executável,
o especial é baixo+ataque, `src/main.cpp:463`), não há Slots 1–3
customizáveis, não há Ultimate de barra cheia (o especial custa 25 de
"focus", que já começa em 60/100 e regenera passivamente —
`HunterCombat.hpp:84-85`, `src/HunterCombat.cpp:912-915,1043`), não há
ordem de desbloqueio 2/3/4/5/6/7/8 (tudo aberto desde a fase 1, ver C-01)
e **não há poção** (busca potion/poção: 0; a única cura é +20 ao achar o
segredo, `src/HunterCombat.cpp:1038`). Valores também fora: herói com
140 HP (canônico 100 na fatia), golpes de 7,5–20 de dano **por pulse** com
até 10 pulses (canônico: neutro 8/8/12, cima 10, frente 12, baixo 18,
Slot 1 16/cd 6 s, Slot 2 20/cd 8 s, Slot 3 22/cd 10 s+15 aura, Ultimate
60/barra 100).

**A construir na implementação:** entrada semântica direcional + Slots 1–3 customizáveis
(desbloqueio nas fases 5/6/7) + Slot 4 Ultimate (fase 8, barra cheia 100) +
poção como ação própria curando **+35% do HP máximo** (35 na fatia), com os
valores canônicos acima e hits contados multi-tick do cálculo (Slot 1 = 4,
Slot 2 = 2, Ultimate = 8) sem mudar o dano.

## C-07 — Janela de combo de 1,6 s — **DIVERGE** (maior)

A janela que mantém o contador é `kComboDecayTicks = 300` ticks a 120 Hz =
**2,5 s** (`src/HunterCombat.cpp:29`), renovada a cada hit
(`src/HunterCombat.cpp:528`) e ainda **pausada durante o slow-mo**
(`src/HunterCombat.cpp:826-839`). O canônico é janela fixa de **1,6 s =
192 ticks**, correndo em tempo real. (A janela de encadeamento da cadeia,
52 ticks, `src/HunterCombat.cpp:28`, é outra coisa e também não é a
canônica.) Não foi medido em jogo nesta rodada; o valor declarado já
diverge, então não há o que medir antes de corrigir.

**A construir na implementação:** `kComboDecayTicks = 192`, sem pausa no slow-mo (pausa só em
transição de forma, se a proposta do cálculo for aprovada), e teste que
meça a quebra em 1,6 s ± 1 tick.

## C-08 — Combo longo conforme hits×HP — **DIVERGE** (bloqueante)

O "200+ hits" da demonstração é artefato de contagem, não a curva calculada do jogo:
- Multi-pulse inflado em golpe comum: a cadeia de 7 golpes soma **25 hits
  contados e 323 de dano** (pulses 1/1/2/3/10/3/5;
  `src/HunterCombat.cpp:113-224`), média de 12,9 de dano/hit. Repetir a
  mesma cadeia é a estratégia ótima — o oposto de "variar golpes sustenta".
- O teste que "prova" 200+ hits **infla o alvo na mão**: põe os inimigos
  com 6.000 HP (`tests/descent_tests.cpp:359-367`) e ainda cura o herói no
  meio (`tests/descent_tests.cpp:374-376`). Não prova nada sobre o jogo.
- Com o dano do próprio código, os hits para matar são: Guardião (620 HP)
  **~48** (canônico ~94), chefões comuns ~60–130 (canônico 94–118, mas
  deslocados), humanos ~74–186 (canônico 132–195), Anjo ~217 e Besta ~255
  (canônico ~195/~205), **Drácula ~619 e Lúcifer ~759** (canônico ~231 e
  ~253, teto ~300) — porque não há progressão de dano do herói
  (mult 1,00 → 3,65) e o HP dos finais (8.000/9.800 somando formas) foi
  chutado sem a conta. Lacaios da fase 1 têm 85–119 HP ≈ 7–9 hits
  (`src/HunterCombat.cpp:349-366`), contra 3–5 do lacaio comum canônico.
- Ranks D…SSS/ABYSSAL com limiares inventados (200 = SSS, 250 = ABYSSAL;
  `src/HunterCombat.cpp:227-253`) não são os marcos da fatia (10/25/50 no
  caminho, 100 no Guardião).

**A construir na implementação:** adotar a curva do cálculo hits×HP inteira (HP por chefão na
tabela §Correções; lacaios 3–5 hits; progressão de dano/HP do herói;
multi-tick só em Slot 1/2/Ultimate) e reescrever o teste de combo para
medir contra HP canônico, sem inflar alvo nem curar o herói.

## C-09 — Slow-mo nos gatilhos combinados — **DIVERGE, parcial** (maior)

**Bate em espírito:** esquiva perfeita dispara slow-mo
(`src/HunterCombat.cpp:597-619`), mundo a 0,22× por 90 ticks = 0,75 s
(`src/HunterCombat.cpp:24,34`), perto da proposta calibrada (0,8 s, 0,30×).
**Diverge:** sem cooldown interno (proposta: 4 s; aqui a esquiva perfeita
ainda zera o cooldown da esquiva, `src/HunterCombat.cpp:602`), timer do
combo pausado durante o slow-mo (C-07), +15% de dano durante o slow-mo
inventado (`src/HunterCombat.cpp:515-517`), +35 de focus de presente
(`src/HunterCombat.cpp:601`), janela de esquiva perfeita de 14 ticks
(0,117 s) e invulnerabilidade de 16 ticks (0,133 s) sem registro contra os
valores de referência (≤0,12 s / 0,22 s). Gatilho de quebra de postura:
não existe (não há postura).

**A construir na implementação:** 0,8 s reais, mundo 0,30×, herói 1,0×, cooldown interno 4 s,
timer do combo em tempo real, sem bônus de dano/focus; declarar duração/
fator em dado (C-11), não em constante solta.

## C-10 — Dano localizado, gravidade Castlevania, telegrafias — **DIVERGE, parcial** (maior)

- Dano localizado: **falta.** Só há flash genérico de 8 ticks no corpo
  inteiro (`src/HunterCombat.cpp:525`; render em
  `src/DarkCartoonRenderer.cpp:791-797`). Sem estados de ferida por limiar
  (70/40/15%), sem ponto fraco, sem número de dano no ponto do golpe.
- Gravidade assimétrica existe, com valores fora do canônico: subida −34,
  descida −48 (`src/HunterCombat.cpp:12-14`) contra −36/−52 registrados;
  coyote 12 ticks = 100 ms (canônico 83 ms) e buffer 14 ticks = 117 ms
  (canônico 100 ms) (`src/HunterCombat.cpp:25-27`). Pulo duplo existe, mas
  liberado desde o início (C-01) em vez de desbloqueio.
- Telegrafias **abaixo do mínimo**: lacaio 22 ticks = 183 ms, chefão 30
  ticks = 250 ms, forma 2 20 ticks = 167 ms
  (`src/HunterCombat.cpp:739-745`), contra ≥0,45 s (pesados ≥0,75 s).

**A construir na implementação:** valores canônicos de gravidade/coyote/buffer; telegrafia
mínima 0,45 s/0,75 s como dado por ataque; dano localizado por limiar de HP
desenhado no corpo (proposta do cálculo §8) antes de escalar arte.

## C-11 — Números vindos dos CSV migrados — **FALTA** (bloqueante)

Nenhum número vem de dado: campanha, chefões, golpes, HP, IA e iluminação
são constantes e fórmulas em C++ (`src/CampaignData.cpp` inteiro;
`src/HunterCombat.cpp:11-37,113-224,338-389`). Busca por CSV/JSON/arquivo
de dados em `games/umbra_descent/`: 0. É a inversão do fluxo oficial (CSV é
a fonte dos números; código consome). Sem isso, cada correção de cânone
vira patch de código e o validador do pacote não tem o que conferir.

**A construir na implementação:** consumir os CSV migrados via conversor (heróis, lacaios,
chefões, ataques, fases/ondas) com validador limpo; constante de
balanceamento em código só como fallback declarado. Pré-requisito do nosso
lado: migração dos CSV ao cânone (issue 4) — hoje eles ainda têm IDs
antigos, então o Antigravity não deve consumir os CSV atuais como estão.

## C-12 — Fases 1–9 de ponta a ponta, checkpoints, recompensas — **FALTA** (bloqueante)

Não há fase para atravessar: cada fase é a mesma arena fechada
(`-14,5…14,5`, `src/HunterCombat.cpp:11,266-286`), limpar as ondas marca
`phase_cleared` e avança sozinho (`src/HunterCombat.cpp:756-763`;
`src/main.cpp:507-516`). Sem travessia, sem checkpoints (busca: 0), sem
recompensas, sem save de progresso (o único "save" é salvar frame PPM,
`src/DarkCartoonRenderer.cpp:1368`), sem diálogos, sem menus (só CLI e
pausa). Morrer recarrega a fase inteira (`src/main.cpp:517-525`).

**A construir na implementação:** fases 1–9 desenhadas (travessia + arenas), checkpoints que
nunca obriguem repetir >90 s, recompensas da fatia, save versionado de
progresso; evidência headless/gravação por fase.

## C-13 — Duração medida por fase — **FALTA** (maior)

Sem nenhuma medição registrada (nem no código, nem em relatório do
construtor — nenhum relatório por item acompanhou a demonstração). Estruturalmente, uma
arena de 1–5 ondas dos mesmos arquétipos não dura 3–5 min, e o chefão da
fase 10 com ~48 hits para matar (C-08) não dura os ~95 s aprendidos do
cálculo (nem os 2–3,5 min da redação antiga do checklist).

**A construir na implementação:** telemetria mínima por fase/luta (duração, hits, maior combo,
uptime, Ultimates, poções, dano recebido) e mediana medida no playtest;
aceite pela banda do cálculo (duração ±20% do alvo, uptime 30–45%).

## C-14 — Build limpa, ctest sem regressão — **FALTA, não verificado** (maior)

Não compilado nesta rodada (auditoria estática). O commit alega 2.129
checks do `umbra_descent_tests` e 9.848 no total
(`044e40d`, mensagem do commit) — alegação do construtor, não reverificação.
Os testes existentes (`tests/descent_tests.cpp`, 788 linhas) verificam a
casca (151/5/10, chefões nas fases, formas) mas **codificam as
divergências**: comentário "all 8 named bosses"
(`tests/descent_tests.cpp:166`), nome só precisa ser não-vazio
(`tests/descent_tests.cpp:204`), combo provado com alvo inflado (C-08).
Nenhum teste trava nome canônico, janela de 1,6 s, HP canônico, mapa da
fatia ou invocação do Guardião.

**A construir na implementação:** bootstrap com build limpa + `ctest` registrado (total real,
0 falhas) e testes novos nomeados para cada regra canônica corrigida;
teste que codifica divergência é reescrito, não mantido verde.

## C-15 — 60 fps no aparelho de referência / mobile — **FALTA** (bloqueante para PC+mobile)

Sem mobile: busca por touch/Android em `games/umbra_descent/`: 0; entrada é
teclado/mouse via GLFW (`src/main.cpp:457-463`), sem botões de toque
configuráveis nem gamepad mapeado para as ações do jogo. Sem medição de
fps em cena nenhuma; resolução default 960×540 (`src/main.cpp:35-36`)
contra base 1920×1080 responsiva. Não é "não se aplica" registrado com
spike declarado: é ausência sem declaração, então o item fica **falta**,
não "passa".

**A construir na implementação:** spike mobile do Marco 0 (issue 7) com critérios escritos
antes (60 fps/10 min, 3 toques simultâneos, 10× suspender/retomar) e
medição de frame time nas cenas da fatia no desktop a 1920×1080.

## C-16 — Arte no traço aprovado (gótico à mão / Demon Slayer) — **DIVERGE** (bloqueante)

O visual é dark cartoon por pós-processo (quantização cel + contorno Sobel
+ vinheta, `src/DarkCartoonRenderer.cpp:947-1060`) sobre **sprites
procedurais** gerados em código — caçador 64×96, dois inimigos reaproveitados
para todos os lacaios e chefões (`src/DarkCartoonRenderer.cpp:68-92,800-815`)
— e um caçador 3D glTF articulado procedural
(`src/DarkCartoonRenderer.cpp:503`). Não há flipbook 2D, atlas, PNG de arte
à mão nem silhueta distinguível dos 7 lacaios da fatia (são 2 sprites para
o jogo inteiro). O pós-processo pode servir de referência de clima; a arte
em si é o sprite procedural que o cânone rejeita como final.

**A construir na implementação:** extensão flipbook texturizado do motor (issue 3: atlas +
sidecar, quad com `uv_rect`) e arte da fatia no traço aprovado; até lá,
declarar placeholder e não apresentar o procedural como visual final.

---

## O que a implementação do jogo precisa construir (em ordem)

1. **Conteúdo do Blood Song ausente:** 0/5 heróis nomeados, 3 arquétipos
   genéricos em vez de 45 lacaios, fatia 1–10 inexistente (C-01/C-03).
2. **8 chefões com nome inventado + "8 chefões" no help/dump/CMake** —
   resíduo do ditado contra o cânone de 16 (C-05).
3. **Combate é outro jogo:** cadeia fixa de 7 golpes multi-pulse, sem
   direcionais/Slots/Ultimate/poção/desbloqueios; tudo aberto desde a
   fase 1 (C-06).
4. **Hits×HP fora da curva nos dois extremos:** Guardião ~48 hits
   (canônico ~94), Lúcifer ~759 (canônico ~253, teto ~300); teste de 200+
   com alvo inflado à mão (C-08).
5. **Números hardcoded, zero CSV** — inverte o fluxo oficial e impede
   validação por dado (C-11).
6. **Escala antes do portão:** 151 fases/boss rush apresentados como
   campanha, sem fatia vertical aceita (C-02).
7. **Arte procedural** em vez de flipbook gótico à mão; sem mobile/toque
   (C-15/C-16).

## Roteiro de implementação do Blood Song sobre o motor (para o Antigravity consumir)

Prompt conceitual — **não implementar motor novo nem escalar conteúdo
antes do portão**; construir a camada do jogo sobre o Umbra25D na ordem
abaixo, com `ctest` verde a cada passo e relatório por item C-01…C-16
ao final. A demonstração `umbra_descent` serve de referência/prova do
motor, não de base de conteúdo do jogo. Pré-requisitos do nosso
lado, em paralelo: CSV migrados ao cânone (issue 4) e prompts corrigidos;
sem eles, consumir as tabelas deste documento como fonte provisória
declarada.

### Passo 1 — Nomes e apresentação (C-05/C-02)
- Renomear chefões (nome exibido e ID): 10 Guardião da Floresta
  (`guardiao_da_floresta`), 20 Corpo Apodrecido do Pântano, 40 Demônio da
  Miragem, 50 Serpente do Deserto, 70 Gárgula Suprema, 80 Cavaleiro
  Amaldiçoado, 100 Guardião da Lava, 110 Demônio do Abismo. Manter 30/60/
  90/120/130/140/150/151. Lúcifer: forma 1 humana, forma 2 demônio,
  declarado em dado.
- `src/main.cpp:110,117,138` e `CMakeLists.txt:168`: "8 chefões/bosses" →
  16. Título: Blood Song. Apresentar o executável como protótipo da fatia,
  não campanha oficial; Boss Rush/fases 11–151 atrás do portão.
- Registrar decisão de versão 1.1.0 × 1.1.1 (autor) no CHANGELOG.

### Passo 2 — Dados canônicos no lugar de constantes (C-11/C-01)
Consumir CSV→runtime (ou, provisoriamente, tabelas de dado versionadas com
os mesmos campos): 5 heróis (Alaric von Kreiger/vermelha, Roderick
Arthurion/azul, Morgana Salem/roxa, Calenor Silvanthir/verde elfa, Borin
Stonefist/amarela; Seraphina fora), 45 lacaios (9/estágio), 16 chefões,
10 cenários, ataques com `hits_contados`/`hitstop_ms`. HP canônico dos
chefões (cálculo hits×HP §4.2):

| Fase | Chefão | HP código → canônico | Hits código → canônico |
|---:|---|---:|---:|
| 10 | Guardião da Floresta | 620 → **850** | ~48 → ~94 |
| 20 | Corpo Apodrecido do Pântano | 780 → **1.200** | ~60 → ~118 |
| 30 | Senhor da Floresta | 950 → **1.500** | ~74 → ~132 |
| 40 | Demônio da Miragem | 1.080 → **1.800** | ~84 → ~142 |
| 50 | Serpente do Deserto | 1.220 → **2.150** | ~94 → ~153 |
| 60 | Sultão das Areias | 1.350 → **2.550** | ~104 → ~163 |
| 70 | Gárgula Suprema | 1.520 → **2.800** | ~118 → ~162 |
| 80 | Cavaleiro Amaldiçoado | 1.680 → **3.250** | ~130 → ~172 |
| 90 | Senhor do Castelo | 1.850 → **3.650** | ~143 → ~176 |
| 100 | Guardião da Lava | 2.040 → **3.550** | ~158 → ~178 |
| 110 | Demônio do Abismo | 2.220 → **4.050** | ~172 → ~175 |
| 120 | Senhor do Submundo | 2.400 → **5.100** | ~186 → ~195 |
| 130 | Anjo Caído | 2.800 → **5.450** | ~217 → ~195 |
| 140 | Besta Primordial | 3.300 → **6.100** | ~255 → ~205 |
| 150 | Drácula (2 formas) | 8.000 → **7.350** (3.400+3.950) | ~619 → ~231 |
| 151 | Lúcifer (2 formas) | 9.800 → **8.400** (3.800+4.600) | ~759 → ~253 |

Hits do código estimados pela média da cadeia atual (12,9 dano/hit); com a
progressão canônica (dano do herói ×1,00→3,65, HP 100→260) os hits
canônicos são os da última coluna. Limiares 65/35% nos chefões de forma
única; 50% na troca de forma de Drácula/Lúcifer.

### Passo 3 — Fatia vertical 1–10 com Alaric (C-03/C-04/C-12)
Mapa de estreia: 1 Galho-Vivo (32 HP), 2 Sapo-Gigante Venenoso (24, cospe
veneno e salta para longe; não voa), 3 Névoa-Espectral (28), 4
Raiz-Subterrânea (20, agarra os pés; não explode), 5 Inseto-Carne (40 pool,
enxame; estreia Slot 1), 6 Espírito da Árvore Morta (56, suporte que cura
aliado; estreia Slot 2), 7 Cascudo Apodrecido (110, tanque; estreia
Slot 3), 8 Ultimate, 9 combinação, 10 Guardião da Floresta (850 HP, 65/35%,
invoca Galho-Vivo só na fase B, ≤2 ativos/≤4 total, janela 1,8 s).
Musgo-Corpo/Cobra fora da fatia. Fases com travessia, checkpoints,
recompensas e save; duração alvo 3–5 min nas comuns.

### Passo 4 — Combate canônico (C-06/C-07/C-08/C-09/C-10)
- Direcionais: neutro 8/8/12 (0,32/0,32/0,45 s), cima 10/0,50 s, frente
  12/0,45 s, baixo 18/0,65 s; aura +3 básico/+4 direcional.
- Slots 1–3 customizáveis: 16/cd 6 s (4 hits contados), 20/cd 8 s (2),
  22/cd 10 s + 15 aura (1); Slot 4 Ultimate 60/barra 100 (8 hits contados).
  Desbloqueio 5/6/7/8; slot bloqueado não dispara.
- Poção: ação própria, +35% do HP máximo, uso 0,7 s interrompível só por
  dano pesado.
- Janela de combo fixa 1,6 s (192 ticks), sem decay, sem pausa no slow-mo.
- Slow-mo: esquiva perfeita (≤0,12 s, invuln 0,22 s) → 0,8 s reais, mundo
  0,30×, cooldown interno 4 s, sem bônus de dano.
- Gravidade −36 subida/−52 descida, coyote 83 ms, buffer 100 ms;
  telegrafia ≥0,45 s (pesados ≥0,75 s) em dado.
- Remover relíquias inventadas do caminho e o "tudo desbloqueado".

### Passo 5 — Arte, mobile e evidência (C-13/C-14/C-15/C-16)
Flipbook texturizado (issue 3) com arte da fatia no traço aprovado;
placeholder declarado até lá. Spike mobile (issue 7) antes de prometer
mobile. Telemetria por fase/luta, build limpa + `ctest` registrado,
testes nomeados por regra canônica (nome, HP, janela 1,6 s, mapa da fatia,
invocação 65/35% ≤2/≤4, slot bloqueado, poção +35%) e relatório do
construtor item a item. **Portão:** playtest da fatia aceito pelo autor
antes de qualquer conteúdo das fases 11–151.

## O que este relatório não afirma

- Não afirma demo/GDD do Blood Song aceito ou reprovado — segundo o autor,
  no Antigravity só foi criado o motor; a implementação do jogo ainda está
  por fazer. Também não afirma build verde, 60 fps ou duração de fase:
  nada disso foi executado ou medido nesta rodada; são evidências a
  produzir na implementação.
- Valores marcados como proposta no cálculo hits×HP (slow-mo, dano
  localizado, bolsa de poções) seguem proposta até playtest/autor; os
  vereditos acima usam o cânone travado e a decisão calculada delegada.
