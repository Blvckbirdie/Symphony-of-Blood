# Blood Song — Grau de sangue e ferida em tela

**Decisão sob delegação do autor — 2026-12-24.** O autor delegou gerar o grau
de sangue com base no estipulado. Este documento fecha a pendência registrada
na ficha técnica estética (§5 e Anexo A, item 5) e no cálculo hits×HP (§8).
Vale até o autor corrigir; correção dele prevalece sobre qualquer número aqui.

**Base estipulada:** hack and slash gótico desenhado à mão, traço Demon
Slayer/dark cartoon, dano localizado (região, força, ângulo e ponto de
impacto), auras vibrantes por herói, fidelidade total à imagem aprovada,
combos longos (lacaios 3–5 hits, chefões 94–253 hits), fatia vertical das
fases 1–10 com Alaric, Guardião da Floresta com 850 HP e limiares de 65%/35%
invocando Galho-Vivo, Android + iOS + PC jogáveis (teto mobile é o piso
de leitura nas três), alvo de 60 fps.

---

## 1. Decisão em uma frase

**Sangue estilizado pintado, escuro e legível — nunca gore realista.**
O impacto se lê pela ferida pintada na região atingida, por um jato curto de
partículas em forma de pincelada e pelo acúmulo de marcas nos limiares de HP;
não há vísceras, desmembramento, decapitação, ossos expostos em humanos nem
poças persistentes. O teto visual é o de um desenho animado sombrio para
adolescentes/adultos jovens, não o de um jogo de terror corporal.

Regra-mãe de leitura: **o sangue confirma o acerto; a aura, a silhueta e a
telegrafia continuam mandando na tela.** Se o sangue esconder personagem,
arma, aura ou marcação de perigo, está acima do grau — reduz-se o sangue,
nunca a leitura.

## 2. Escala prática por tipo de golpe

Cinco graus de emissão (S0–S4). O grau é função do golpe e do resultado
(acerto limpo, bloqueio, ponto fraco), não sorteio: o mesmo golpe no mesmo
contexto emite sempre o mesmo grau, para o jogador aprender a ler dano.

| Grau | Golpes (referência Alaric) | Partículas | Duração | Ferida pintada | Leitura pretendida |
|---|---|---:|---:|---|---|
| **S0 — sem sangue** | Bloqueio, acerto em escudo/placa íntegra, golpe em fantasma/névoa, erro de alcance | 0 de sangue; faísca de aura/impacto ≤6 | 0,15–0,25 s | Nenhuma; risco claro na placa | "Não entrou" |
| **S1 — corte leve** | Neutro 1 e 2 (8 de dano), projétil do Slot 3, tick individual de multi-hit | 4–8 gotas/pinceladas | 0,30–0,45 s | Risco fino escuro na região, some em 2–3 s se não houver acúmulo | "Acertou" |
| **S2 — corte pesado** | Neutro 3 (12), investida/frente (12), Slot 2 por tick, aéreo final | 8–14 | 0,40–0,60 s | Corte pintado visível (ver §5), persiste até o próximo limiar | "Acertou forte" |
| **S3 — impacto maior** | Lançador/cima (10, pelo ângulo), esmagamento/baixo (18), Slot 1 ao fechar o giro, acerto em ponto fraco (×1,5) | 14–22 | 0,50–0,70 s | Corte largo ou rachadura pintada + mancha na roupa/placa | "Abriu o inimigo" |
| **S4 — clímax** | Ultimate (8 ticks, emissão só no 1º, 4º e 8º tick), golpe de morte em chefão, quebra de postura/placa | 22–32 no tick final; ≤10 nos ticks intermediários | 0,60–0,90 s | Ferida maior do repertório + escorrimento curto; sem explosão corporal | "Momento decisivo" |

Regras da escala:

- **Multi-tick não multiplica sangue.** Slot 1 (4 hits contados), Slot 2 (2)
  e Ultimate (8) emitem por *swing/tick selecionado*, nunca 4×/8× o grau de
  um corte. Combo de 200–300 hits não pode virar névoa vermelha permanente:
  em juggle ou sequência rápida sobre o mesmo alvo, emissões S1 repetidas em
  menos de 0,25 s fundem-se numa só (a ferida pintada é quem acumula).
- **Ângulo manda na direção.** Partículas e escorrimento saem no sentido do
  golpe (lançador joga para cima e para trás; esmagamento joga para baixo e
  para os lados; investida atravessa no sentido do avanço), coerente com
  hitstop e knockback do dano localizado já travado.
- **Cor:** sangue em vermelho seco escuro, na família do `#7A1622` da paleta,
  com contorno de nanquim e um único brilho pintado. Nunca o vermelho vivo da
  aura do Alaric (`#E62E3D`): aura é luz, sangue é matéria escura — é assim
  que os dois vermelhos coexistem sem confundir. Criaturas sem sangue humano
  sangram a própria matéria (seiva escura, icor violeta, cinza-brasa, luz de
  alma), sempre mais escura e suja que qualquer aura de herói, conforme a
  regra de cores reservadas da ficha (§3).
- **Chão:** respingo no chão só em S3/S4, como mancha pintada irregular de no
  máximo 0,6× a largura do alvo, desvanecendo em 6–10 s. Teto de 12 manchas
  simultâneas por arena; a mais antiga some ao entrar a 13ª. Mancha nunca
  cobre marcação de perigo no chão (vermelho translúcido tremulante é
  reservado a perigo — ficha §3).

## 3. Região do corpo (dano localizado)

A ferida aparece **onde o golpe pegou**. Seis regiões canônicas para arte e
código, ancoradas no sprite: cabeça/pescoço, torso, braço (o da arma e o
livre contam separados quando a pose distingue), perna, asa/cauda/apêndice e
núcleo/placa (ponto fraco). Regras por região:

- **Cabeça/pescoço:** mesmo grau de partículas do golpe, **sem** bônus de
  gore. Ferida é risco/corte pintado no rosto ou na gola; nada de garganta
  aberta, olho vazado ou cabeça separada. Em chefão humano, o rosto continua
  reconhecível até a morte — identidade é fidelidade à imagem aprovada.
- **Torso:** região principal de acúmulo; é onde as marcas de limiar (§4) se
  concentram e onde a roupa/placa rasga ou racha.
- **Braço/perna:** corte ao longo do membro, escorrimento para baixo pela
  gravidade da pose. Membro nunca é cortado fora, nem em morte.
- **Asa/cauda/apêndice:** rasgos e furos pintados na membrana, penas/escamas
  soltando como partículas sólidas (contam no orçamento do grau). Asa rasgada
  é leitura de progresso em chefão voador.
- **Núcleo/placa/ponto fraco:** em vez de mais sangue, **vaza luz ou matéria
  da criatura** (núcleo exposto, placa rachando) — é o sinal visual do ×1,5
  do cálculo hits×HP (§8), distinto de sangue comum para o jogador mirar ali.
- **Região errada é defeito bloqueante** na revisão de GIF (ficha §11):
  ferida desenhada fora do ponto de impacto reprova a unidade, qualquer que
  seja o grau.

## 4. O que aparece em cada categoria e acúmulo por limiar de HP

### 4.1 Lacaio (3–5 hits para matar; elite 11–15)

Cada hit precisa contar, porque são poucos: S1 no primeiro acerto já deixa
risco visível; S2/S3 deixam corte pintado que **não some** até a morte. No
último terço do HP, o lacaio já carrega 1–2 cortes legíveis — o jogador lê
"falta pouco" sem barra. Morte: emissão S3 (não S4) + dissolução em cinza/
aura da criatura em 0,6–1,0 s; o corpo não fica no chão sangrando nem vira
pedaços. Lacaio pequeno (90–140 px em jogo) usa o mesmo grau com partículas
maiores em relação ao corpo (ver §6) e no máximo 2 feridas pintadas
simultâneas — mais que isso vira borrão.

### 4.2 Chefão (94–253 hits; limiares de fase em 65% e 35%)

Com ~100–250 hits, ferida por hit permanente saturaria o sprite em segundos.
O acúmulo é por **limiar**, casado com as fases da luta já travadas:

| Faixa de HP | Estado pintado (camada de ferida) | Emissão |
|---|---|---|
| 100–66% | Íntegro; riscos S1 somem em 2–3 s; no máximo 1 corte S2/S3 visível por vez, desvanecendo em ~6 s | Grau normal da tabela §2 |
| **65% (limiar 1)** | **Primeira marca permanente:** corte/rachadura maior na região mais atingida até ali (ou no torso, se disperso), roupa/placa danificada, escorrimento curto. É o mesmo instante da mudança de fase/invocação — no Guardião da Floresta, a invocação do Galho-Vivo aos 65% ganha essa marca como assinatura visual | S3 uma vez, no golpe que cruza o limiar |
| 64–36% | Ferido: marca do limiar 1 permanece; até 3 cortes simultâneos; postura/animação já reflete dano onde a ficha do chefão prevê | Grau normal; S1 não some mais, funde-se às marcas |
| **35% (limiar 2)** | **Segunda marca permanente**, maior que a primeira, em região distinta da primeira sempre que possível; ponto fraco mais exposto (luz vazando); no Guardião, segunda invocação de Galho-Vivo com a marca correspondente | S3 uma vez, no golpe que cruza o limiar |
| 34–1% | Colapsando: as duas marcas + até 2 cortes adicionais (teto de 4–6 marcas no sprite, conforme tamanho); escorrimento lento ocasional em idle, sem emissão contínua | Grau normal; nenhum aumento de partículas por estar morrendo |
| 0% (morte) | Emissão S4 única + queda/dissolução conforme a ficha (humano cai e a aura/trevas se apagam; monstro dissolve em cinza/matéria). Sem explosão, sem desmembramento, sem câmera lenta sobre ferida | S4 |

Teto de cobertura: marcas pintadas ocupam no máximo **~12% da área do
sprite** do chefão (e ~15% no lacaio, que é menor). Acima disso, marcas novas
substituem as mais antigas em vez de somar. O jogador lê progresso pelo
*estado* (íntegro → marcado → colapsando), não pela quantidade de vermelho.

### 4.3 Herói (Alaric na fatia; vale para os cinco)

Herói sangra **menos** que inimigo do mesmo grau — ele é a referência de
leitura do jogador e a fidelidade à imagem aprovada não pode ser coberta de
vermelho. Acerto leve: S1 reduzido (2–5 partículas, sem ferida permanente).
Acerto pesado/assinatura (≥16% do HP máximo): S2 com corte pintado que some
em ~5 s. Abaixo de 50% de HP: um rasgo permanente na roupa/capa; abaixo de
25%: segundo rasgo + aura tremulando mais fraca (o sinal principal é a aura e
a barra, não o sangue). Poção ou checkpoint limpa as marcas. Morte do herói:
sem emissão S4 — a aura se apaga e ele cai, como já prevê a tela de morte da
ficha (§7). Rosto do herói nunca recebe ferida permanente.

## 5. Partículas × ferida pintada no sprite

Duas camadas com donos diferentes — esta separação é a decisão de produção
mais importante do documento:

- **Partículas são do motor (runtime), não do GIF.** Jato, gotas, respingo de
  chão e escorrimento curto são sprites de pincelada reutilizáveis (4–6
  formas pintadas à mão, rotacionadas e espelhadas), emitidos por código no
  ponto e ângulo do impacto, com pooling e sem colisão física. Orçamento:
  ≤32 partículas de sangue por emissão S4, vida de 0,3–0,9 s, teto de ~120
  partículas de sangue vivas simultâneas em combate (dentro do orçamento
  geral de partículas mobile da ficha §10: ≤40 por golpe de aura, ≤150 de
  ambiente — sangue não pode estourar o frame de 60 fps). Nenhum GIF de
  movimento carrega partícula de sangue desenhada quadro a quadro.
- **Ferida pintada é camada separada sobre o sprite limpo.** Cada sujeito tem
  uma folha de feridas (overlay) com as marcas por região e por estado
  (risco leve, corte, marca de limiar 1, marca de limiar 2), desenhada no
  mesmo traço, ancorada às regiões do §3 e ligada/desligada por código
  conforme HP e último impacto — mesmo princípio da camada separada do rastro
  de golpe (ficha §2). O sprite-base e os GIFs de movimento permanecem
  **limpos e fiéis à imagem aprovada**; sangue nunca é assado no desenho-base.
- Consequência prática: mudar o grau depois (ou desligar, §7) é trocar
  parâmetros e overlays, não redesenhar personagem. E a revisão de GIF
  continua conferindo identidade/movimento sem sangue escondendo o traço.

## 6. Limites de leitura em tela mobile pequena

Referência: herói ≈220 px em jogo a 1920×1080 (ficha §4), celular em paisagem.
Em tela pequena o risco é duplo: partícula some (pequena demais) ou vira
borrão (grande demais sobre lacaio de 90 px). Limites:

- **Tamanho mínimo:** gota/pincelada individual ≥6 px na resolução base
  1920×1080 (≈3 px num celular 960×540 efetivo ainda se lê como ponto
  escuro contra fundo claro de aura; abaixo disso é ruído). Ferida pintada
  mínima: comprimento ≥18% da altura do sprite do alvo — risco menor que
  isso não entra, funde-se ao próximo grau.
- **Tamanho máximo:** nenhuma partícula maior que 12% da altura do alvo;
  jato total não ultrapassa 1,2× a largura do alvo, para não invadir o
  vizinho e fingir acerto em quem não foi atingido.
- **Contraste:** sangue escuro sobre fundo escuro some; toda emissão leva
  contorno de nanquim ou halo claro de 1–2 px do lado da luz, igual ao rim
  light dos personagens. Teste de aceite: screenshot em tamanho real de
  celular, brilho médio, fundo do Estágio 1 — o acerto S1 precisa ser
  identificável num olhar de 0,5 s sem pausar.
- **Não competir com HUD nem com perigo:** sangue não emite sobre a barra de
  vida do chefão, contador de combo nem marcação de perigo no chão; se o
  impacto for ali, a emissão encurta. Flash de impacto continua sendo efeito
  de código breve e desligável (ficha §7, redução de flashes), nunca
  clarão vermelho de tela cheia.
- **Densidade em arena:** com vários lacaios, o teto global de partículas
  (§5) corta primeiro as emissões S1 repetidas dos alvos secundários; o alvo
  do golpe principal e o chefão nunca perdem a emissão. Leitura do acerto
  principal é prioridade sobre realismo de multidão.

## 7. Classificação etária alvo implícita e acessibilidade

**Alvo implícito de classificação: faixa adolescente** — planejar para
ClassInd **14** no Brasil, ESRB **Teen** e PEGI **16** como teto de projeto
(classificação final é dos órgãos/lojas, pelo questionário respondido com
verdade: violência de fantasia com sangue estilizado). Este grau foi desenhado
para **não** cruzar para 16/18 no Brasil nem Mature/PEGI 18: sem gore
realista, sem desmembramento/decapitação, sem vísceras, sem tortura, sem
sangue em herói criança (não há) e sem celebração gráfica da morte. Se uma
ficha futura de chefão pedir algo acima disso (ex.: forma monstruosa com
ferida aberta detalhada), é mudança de classificação alvo e volta ao autor
antes de produzir — não entra por inércia da arte.

**Opção de acessibilidade — "Sangue: Completo / Reduzido / Desligado"** nas
opções, ao lado de redução de flashes e tamanho de botões (ficha §7), com
prévia animada de um acerto S3 ao trocar:

- **Completo (padrão):** este documento inteiro.
- **Reduzido:** partículas −70% (S1 sem emissão, só ferida; S4 vira S2),
  sem respingo no chão, marcas de limiar viram rachadura/rasgo escuro sem
  escorrimento. Leitura de acerto e de progresso preservada.
- **Desligado:** zero partícula e zero vermelho de sangue; acerto lê-se por
  faísca de aura, hitstop, número de dano e rasgo/rachadura cinza-escuro na
  região; morte é só dissolução em cinza/aura. Nenhuma desvantagem de
  gameplay: limiares, ponto fraco (luz vazando) e estados de HP continuam
  visíveis sem sangue.

A opção persiste entre sessões, vale para herói e inimigos igualmente e não
altera classificação etária declarada (declara-se o conteúdo máximo do jogo).

## 8. Impacto na produção: 65 GIFs de lacaios restantes e revisão dos 452

Retrato de produção: 452 GIFs prontos (principais 180/180, chefões 112/112,
lacaios 160/225); restam **65 GIFs de lacaios**. Este grau foi fechado para
custar o mínimo sobre esse retrato:

- **Nenhum dos 452 precisa ser refeito por causa de sangue**, desde que o
  sprite-base esteja limpo. A revisão em curso ganha um item a mais no
  checklist (ficha §11), sem nova rodada completa: classificar cada GIF em
  (a) limpo — aprovado neste item; (b) sangue assado leve e na região certa —
  tolerável como prévia de timing, mas o asset final nasce limpo + overlay;
  (c) sangue assado excessivo, gore ou região errada — bloqueante, refaz só
  aquela unidade. Quem revisa não aprova o próprio conserto (regra vigente).
- **Os 69 restantes nascem limpos.** Dano e morte de lacaio são poses de
  reação (recuo, queda, dissolução) sem sangue desenhado; o sangue entra por
  partícula + overlay no motor. Isso *reduz* trabalho: ninguém pinta jato
  quadro a quadro em 12 quadros por movimento.
- **Trabalho novo, delimitado:** uma folha de feridas (overlay) por sujeito —
  45 lacaios, 16 chefões, 5 heróis (formas duplas de Drácula/Lúcifer contam
  como sujeitos próprios) — com 4 marcas (risco, corte, limiar 1, limiar 2)
  ancoradas às regiões do §3, mais o conjunto único de 4–6 pinceladas de
  partícula e 2–3 manchas de chão. É arte reutilizável entre todos os
  movimentos do sujeito, não por GIF. Para a fatia vertical, basta o
  subconjunto: Alaric, os lacaios das fases 1–10 (incl. Galho-Vivo) e o
  Guardião da Floresta.
- **Manifesto:** a folha de feridas entra como linha própria no manifesto
  (sujeito, regiões ancoradas, canvas igual ao do sprite), no mesmo padrão de
  nomenclatura sujeito-primeiro (ex.: `galho-vivo-feridas-v1.png`). GIF sem
  linha no manifesto continua não entrando (ficha §10).
- **Ordem de execução sugerida:** (1) pinceladas de partícula + overlay do
  Guardião e do Alaric como piloto; (2) validar em tamanho real de celular
  contra os limites do §6; (3) só então gerar overlays em escala e fechar os
  65 GIFs limpos. Piloto reprovado no celular corrige parâmetro, não 452 GIFs.

## 9. Critérios de aceite deste grau (verificáveis)

1. Screenshot de acerto S1, S2, S3 e S4 em tamanho real de celular: grau
   identificável sem legenda e sem esconder silhueta, arma ou aura.
2. Guardião da Floresta em 100%, 64%, 34% e morte: estados distinguíveis só
   pelo corpo, marcas dentro do teto de ~12% de cobertura, invocações de
   Galho-Vivo coincidindo com as marcas de 65%/35%.
3. Combo longo (≥50 hits em arena da fatia; ≥94 no Guardião com invocados)
   sem névoa vermelha permanente e sem queda de fps atribuível a partículas
   de sangue (teto de §5 respeitado em telemetria/contador de partículas).
4. Modos Reduzido e Desligado funcionais, com leitura de acerto, limiar e
   ponto fraco preservada nos dois.
5. Nenhum GIF novo com sangue assado; overlays com linha no manifesto;
   revisão dos 452 com o item (a)/(b)/(c) registrado por unidade.

---

*Decisão sob delegação do autor em 2026-12-24. Não altera cânone de
personagens, números de combate nem a imagem aprovada; fixa apenas o teto e a
escala visual do dano localizado já travado.*
