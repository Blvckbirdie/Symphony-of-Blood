# Blood Song — Revisão parcial dos chefões 80, 90 e 120 (proposta)

> **Estado:** proposta de produção (Frente 4 — Conteúdo), para a issue nº 6 do
> Symphony-of-Blood. **Não é cânone** até o autor aprovar.
>
> **Por que revisão parcial, não ficha nova:** a reconciliação das fichas do
> autor (`docs/umbra25d/06-reconciliacao-fichas.md` §3.2) concluiu que as
> mecânicas do pacote antigo aproveitam **parcialmente** para estes três —
> diferente dos chefões 100/110/130/140, que precisaram de ficha nova
> (`fichas-chefoes-100-110-130-140.md`). Esta revisão mantém o que cabe no
> conceito do autor, descarta o que era do conceito antigo e marca
> **PENDENTE** o que é decisão do autor. Nenhuma mecânica antiga é
> canonizada aqui sem essa marcação.
>
> **Fontes:** fichas do autor (`docs/fichas-personagens.md`: Cavaleiro
> Amaldiçoado, fase 80, "guerreiro preso em uma maldição eterna"; Senhor do
> Castelo, fase 90, "humano; comandante do castelo"; Senhor do Submundo,
> fase 120, "humano; comandante do submundo"); reconciliação §3.2 (origens:
> Sentinela Enferrujado → Cavaleiro Amaldiçoado, "escudo/armadura que rompe
> cabe num cavaleiro; revisar"; Castelão das Areias → Senhor do Castelo,
> "parede de areia/cura era do conceito 'areias'; revisar"; Guardião da Pira
> → Senhor do Submundo, "comandante humano de espada ígnea cabe; revisar");
> narrativa antiga do pacote (`docs/05-narrativa-audio.md`, ainda com nomes
> antigos — usada só como material a revisar, não como cânone);
> `calculo-hits-hp.md` (HP/tempo/hits — decisão calculada sob delegação do
> autor, PR de balanceamento aguardando revisão); padrão das fichas
> 100–140 (limiares 65/35%, telegrafias, janelas, slow-mo, poções).

## Regras comuns (mesmas das fichas 100–140)

1. **Leitura antes de punição:** telegrafia visual + sonora em todo ataque
   relevante; mínimo de 0,45 s, pesados 0,75 s+. No mobile, nada escondido
   atrás dos botões de toque nem dependente só de cor.
2. **Fases da luta em 65% / 35% de HP** (padrão do Guardião da Floresta),
   para o jogador aprender a linguagem uma vez. Sem dano de contato
   passivo alto; checkpoint imediatamente antes da arena, poções repostas
   até o mínimo (2 até a fase 120, pela proposta do cálculo hits×HP).
3. **Janelas de punição claras** após cada ataque pesado e cada transição;
   chefão nunca intocável por mais de 1,4 s seguidos fora de transição
   (regra de ponte da janela de combo de 1,6 s). Slow-mo na esquiva
   perfeita e na quebra de postura/placa (valores propostos no cálculo:
   0,8 s, mundo a 0,30× — **PENDENTE** a regra do autor).
4. **Ultimate nunca obrigatório** e nunca pula um segmento de fase da luta
   (dano de referência do cálculo: ≤8% do HP do chefão). **Fraqueza por
   aura: PENDENTE** — nenhuma ficha exige aura específica. **Herói que
   enfrenta cada chefão: PENDENTE** — fichas funcionam com qualquer um dos
   cinco (Alaric/Roderick/Morgana/Calenor/Borin).
5. **Invocações limitadas** como no Guardião da Floresta (≤2 ativos, ≤4 no
   total, só na fase B, pausa pós-invocação de 1,8 s = janela), quando a
   ficha propõe invocação.
6. **Números:** HP/tempo/hits do `calculo-hits-hp.md` §4.2 (mult = dano do
   herói esperado na fase). Danos de ataque como % do HP do herói da época
   (leve ~11%, pesado telegrafado ~20%, assinatura no máximo 25% — ninguém
   morre de um golpe a partir de HP cheio). Tudo em dado editável
   (`chefoes.csv`), recalibrar só HP após playtest.
7. **Animações de chefão:** ~8 movimentos (manifesto: idle, andar, ataques
   assinatura com telegrafia, stagger, dano localizado, morte, entrada),
   flipbook desenhado à mão, traço Demon Slayer, fidelidade à imagem
   aprovada.

---

## 1. Cavaleiro Amaldiçoado — fase 80 (Estágio 3, Castelo no Deserto)

**Conceito do autor:** guerreiro preso em uma maldição eterna.
**Revisão:** do Sentinela Enferrujado aproveita o **escudo/armadura que
rompe** — cabe num cavaleiro. Não aproveita a identidade de "sentinela"
(máquina de guardar porta): aqui quem luta é um homem preso, e a maldição
precisa aparecer na mecânica, não só no nome.

### Leitura visual

- Cavaleiro alto de armadura negra rachada em desenho gótico à mão, elmo
  com viseira escura de onde vaza luz fria, capa rasgada que se move contra
  o vento, espada longa e escudo com brasão apagado. Correntes finas ligam
  as peças da armadura entre si — a maldição é literal: a armadura não o
  deixa cair.
- **Dano localizado:** cada peça (escudo, peitoral, ombreira, elmo) tem três
  estados — íntegra, rachada (luz fria vazando) e quebrada (peça cai,
  corrente arrebenta). O jogador lê o progresso no corpo dele, sem barra
  extra — mesma linguagem das placas do Guardião da Lava, em duelo.
- Arena: interior do castelo (um dos 2 cenários do Estágio 3), salão com
  pilares quebráveis e vitrais de luz — a luz do vitral é cenário, não
  mecânica de fraqueza (**PENDENTE** se o autor quiser luz como elemento).

### Mecânica central — quebrar a maldição peça a peça

Ele é um duelista defensivo: de frente e com o escudo íntegro, bloqueia e
contra-ataca; a luta é **abrir a guarda dele**:

1. **Bloqueio frontal** com escudo íntegro reduz o dano e o deixa
   contra-atacar após o terceiro golpe bloqueado (leitura: o escudo acende
   a cada bloqueio). Bater de frente sem parar é a armadilha ensinada.
2. **Esmagamento (baixo)** no escudo e nas peças rachadas acelera a quebra;
   **lançador (cima)** por cima do escudo quando ele abaixa para avançar;
   **investida (frente)** para alcançar as costas após o avanço dele.
3. Peça quebrada = **stagger longo** (proposta 2,5–3,5 s) com slow-mo
   curto: a janela de combo. A cada peça que cai, ele fica **mais rápido e
   menos defensivo** — a maldição soltando é também ele ficando perigoso.
4. **A maldição se refaz:** se o jogador demorar demais sem quebrar a peça
   seguinte, as correntes puxam uma peça caída de volta (uma única vez por
   fase da luta, telegrafado pelo som de correntes — PROPOSTA, a validar;
   nunca desfaz HP, só a peça). É o relógio da luta sem cronômetro na tela.

### Fases da luta (65/35%)

- **Fase A (100–65%):** escudo e peitoral íntegros; duelo defensivo, avanço
  de escudo e corte duplo. Ensina: não bater de frente, quebrar o escudo.
- **Fase B (65–35%):** escudo quebrado (ou refeito uma vez); acrescenta
  sequência de 3 cortes e o chamado da maldição — invoca **Servos
  Amaldiçoados** (≤2 ativos, ≤4 total, só nesta fase; pausa de 1,8 s).
  **PENDENTE:** ele comanda servos ou a maldição os chama sozinha? Muda
  diálogo, não a mecânica.
- **Fase C (abaixo de 35%):** elmo rachado, luz fria vazando do rosto que
  não se vê; sem invocações novas; sequências mais longas e rápidas, mas a
  última sempre deixa janela. A última peça é o elmo: quebrá-lo encerra a
  luta — **PENDENTE** do autor o que há embaixo (rosto, vazio, luz) e se ele
  agradece, ataca uma última vez ou simplesmente cai.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Corte duplo | Espada recua e a corrente do braço estica, 0,55 s | 19 por corte (~11% do herói da época) | Esquiva entre cortes; punir o flanco |
| Avanço de escudo | Escudo à frente, botas raspam, 0,65 s | 17 + empurrão | Esquiva lateral para as costas; esmagamento no escudo |
| Contra-ataque do bloqueio | Escudo acende no 3º bloqueio, 0,45 s | 22 | Parar de bater de frente: esquiva ou lançador por cima |
| Sequência de 3 cortes (B+) | Postura baixa e capa contra o vento, 0,60 s | 18 por corte | Esquivar a sequência; punir após o terceiro |
| Chamado da maldição (B) | Correntes vibram e ele ergue a espada, 0,90 s | Invoca Servos (janela de 1,8 s) | Punir na pausa ou limpar com Slot 1 |
| Corte desesperado (C) | Luz vaza do elmo e ele grita, 0,70 s | 26 (~15%) em arco amplo | Esquiva perfeita = slow-mo e janela longa |

### Janelas, recursos e números

- Janelas principais: stagger de peça quebrada (2,5–3,5 s) e pausa
  pós-invocação (1,8 s). Menores: após o terceiro corte e após o avanço.
- **Aura/slots:** Slot 1 limpa Servos sem sair do duelo; Slot 3 racha peça
  alta à distância; Ultimate rende no stagger. Nenhuma aura é fraqueza
  dele (**PENDENTE** exceção narrativa).
- **Poção:** segura durante o chamado da maldição e após o stagger;
  ganância punida de frente para o escudo aceso.
- **HP (cálculo hits×HP):** 3.250, alvo de 175 s, ~172 hits contados,
  mult 2,08. Resistência a lançamento: total (lançador acerta por cima do
  escudo, não o levanta).

### Animações necessárias (~8)

Entrada arrastando correntes; idle de guarda com capa contra o vento;
andar/avançar de escudo; corte duplo e sequência de 3 (telegrafia inclusa);
bloqueio e contra-ataque; peças em 3 estados × 4 peças (rachadura desenhada,
não só tint); stagger de peça quebrada e correntes refazendo a peça; chamado
da maldição; morte — as correntes arrebentam uma a uma e a armadura desaba
vazia ou com ele dentro (**PENDENTE** do autor, ver fase C).

### Critérios de aceite (Antigravity)

- [ ] Bloqueio frontal legível (escudo acende por golpe bloqueado) e
      contra-ataque sempre telegrafado; flanco/costas/esmagamento sempre
      têm resposta.
- [ ] Estados das peças legíveis em tamanho de gameplay no mobile, sem
      depender só de cor; peça refeita no máximo 1× por fase da luta.
- [ ] Slow-mo na quebra de peça e na esquiva perfeita marcada, sem quebrar
      a janela de combo de 1,6 s.
- [ ] Luta vencível sem Ultimate e sem aura específica; duração ~175 s
      (±20%) no playtest de referência; 60 fps no aparelho de referência
      (**PENDENTE**: qual aparelho).

---

## 2. Senhor do Castelo — fase 90 (Estágio 3, Castelo no Deserto)

**Conceito do autor:** humano; comandante do castelo. É o comandante humano
do Estágio 3 (30/60/90/120).
**Revisão:** do Castelão das Areias **não** aproveita a parede de areia/cura
como estava — era do conceito "areias" e cura de chefão sem teto vira
esponja. Aproveita a ideia de **um homem que sustenta o castelo com vontade**:
a mecânica revisada é comando — ele luta com o castelo (portões, armadilhas,
soldados), não com magia de areia. Se o autor quiser manter areia (o castelo
fica no deserto, é plausível), a variante está marcada como **PENDENTE**
abaixo, com teto e interrupção.

### Leitura visual

- Homem de meia-idade em desenho gótico à mão, armadura de comandante
  gasta e manto com o brasão do castelo, espada de comando e chave enorme
  no cinto — a chave é a leitura: ele é o dono das portas. Sem aura de
  herói; a autoridade dele é postura e voz.
- **Dano localizado:** manto rasga, brasão racha, a chave entorta; na fase
  C, ele luta sem manto e sem elmo — o comandante vira só um homem com uma
  espada. A arena também mostra dano: portões e armadilhas quebrados ficam
  quebrados.
- Arena: salão do trono/portão principal (interior do castelo), com dois
  portões laterais, alavancas de armadilha e pilares — o castelo é a arma
  dele e o jogador pode virar a arma contra ele.

### Mecânica central — lutar contra o castelo inteiro

Ele duela como humano (bloqueia, recua, puni ganância — uptime menor, como
os outros comandantes) e **comanda o cenário**:

1. **Ordens telegrafadas:** ele ergue a espada e grita a ordem (áudio +
   gesto + ícone de forma sobre o portão/alavanca). Segundos depois, o
   castelo obedece: portão abre e entram Soldados Corrompidos (invocação
   limitada, fase B), grades caem dividindo a arena por instantes, ou
   armadilha de flechas/lanças dispara em linhas marcadas no chão.
2. **Interromper a ordem:** acertá-lo durante a telegrafia da ordem (0,90 s)
   cancela o comando — agressividade recompensada. **Investida (frente)**
   fecha a distância que ele tenta manter; **lançador (cima)** interrompe
   de perto; **Slot 3** interrompe de longe, gastando aura.
3. **Virar o castelo contra ele:** alavancas podem ser acionadas pelo
   jogador com **esmagamento (baixo)** sobre o mecanismo — a armadilha
   dispara na zona dele, ou a grade cai separando ele dos soldados. Cada
   alavanca tem cooldown e leitura própria (PROPOSTA de interação).
4. **Sem cura infinita:** a cura pela muralha do conceito antigo é
   **removida** nesta revisão. Variante **PENDENTE** do autor: se ele deve
   se sustentar no castelo, que seja um **reparo limitado** — ele recua ao
   trono uma única vez por fase da luta, canaliza 3 s interrompível e
   recupera no máximo um segmento pequeno (proposta: ≤5% do HP), com a
   janela de interrupção como o momento da luta. Sem decisão do autor,
   vale sem cura.

### Fases da luta (65/35%)

- **Fase A (100–65%):** duelo e ordens de armadilha simples (linhas
  marcadas). Ensina: interromper a ordem ou sair da linha.
- **Fase B (65–35%):** ordens de portão — Soldados Corrompidos (≤2 ativos,
  ≤4 total, só nesta fase; pausa pós-ordem de 1,8 s) e grades que dividem
  a arena por instantes (nunca prendem o jogador sem rota).
- **Fase C (abaixo de 35%):** sem soldados novos; ele abandona o comando e
  duela direto, mais rápido e desesperado, com sequência longa de espada
  cuja última abertura é a janela final. O castelo para de obedecer —
  leitura narrativa: a autoridade dele acabou antes da vida dele
  (**PENDENTE** confirmar o tom com o autor).

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Corte de comando | Espada recua em guarda de oficial, 0,55 s | 21 (~11% do herói da época) | Esquiva e punir; ele recua após o corte |
| Ordem: armadilha | Espada erguida + grito + linhas no chão, 0,90 s | 16 por linha marcada | Interromper a ordem ou sair das linhas; esmagamento na alavanca vira a armadilha |
| Ordem: portão (B) | Grito + portão range e luz entra, 0,90 s | Invoca Soldados (janela de 1,8 s) | Punir na pausa; Slot 1 limpa soldados |
| Grade divisória (B) | Correntes soltam poeira sobre a linha, 0,80 s | 14 se estiver na linha; divide a arena | Sair da linha; usar a grade para separar ele dos soldados |
| Sequência do comandante (C) | Manto cai, postura baixa, 0,60 s | 20 por corte, 4 cortes | Esquivar a sequência; punir após o quarto |
| Estocada final (C) | Recua até o trono e aponta a espada, 0,75 s | 30 (~16%) em linha | Esquiva lateral/perfeita = slow-mo e janela longa |

### Janelas, recursos e números

- Janelas principais: ordem interrompida (stagger curto, proposta 1,8 s),
  pausa pós-ordem de portão (1,8 s) e após a sequência da fase C (2,0 s).
- **Aura/slots:** Slot 1 contra soldados; Slot 2 atravessa a grade antes
  de cair; Slot 3 interrompe ordem à distância. Ultimate rende na janela
  da fase C. Nenhuma aura é fraqueza dele (**PENDENTE** exceção).
- **Poção:** segura durante a ordem de portão (ele está ocupado comandando)
  e após interromper uma ordem; nunca nas linhas da armadilha.
- **HP (cálculo hits×HP):** 3.650, alvo de 185 s, ~176 hits contados,
  mult 2,28, uptime 35% (duelo humano). Resistência a lançamento: parcial
  — lançador interrompe ordem, não o mantém no ar (**PENDENTE** regra
  única de lançamento em chefões humanos).

### Animações necessárias (~8)

Entrada pelo portão com a chave girando; idle de comando; andar/recuar de
duelista; corte de comando e sequência da fase C; ordem (espada erguida +
grito) para armadilha/portão/grade; ordem interrompida (stagger); dano
localizado (manto, brasão, chave); morte — ele cai segurando a chave e os
portões se abrem sozinhos (**PENDENTE** o destino da chave/carta de ordens
da narrativa antiga: a carta selada com a nota invertida era do Castelão —
manter, adaptar ou descartar é decisão do autor).

### Critérios de aceite (Antigravity)

- [ ] Toda ordem tem telegrafia de gesto + som + marca no cenário e pode
      ser interrompida acertando ele; ordem não interrompida nunca é dano
      inevitável (linhas sempre evitáveis).
- [ ] Grade nunca prende o jogador sem rota nem separa o jogador do
      checkpoint; alavanca do jogador tem cooldown e leitura próprios.
- [ ] Sem cura de chefão (ou, se o autor aprovar a variante, reparo ≤1×
      por fase, interrompível, teto de HP em dado).
- [ ] Luta vencível sem Ultimate e sem aura específica; duração ~185 s
      (±20%); 60 fps com portões/soldados/armadilhas no aparelho de
      referência (**PENDENTE**: qual aparelho).

---

## 3. Senhor do Submundo — fase 120 (Estágio 4, Submundo Vulcânico)

**Conceito do autor:** humano; comandante do submundo. É o comandante
humano do Estágio 4 e a última luta antes do Núcleo do Abismo (Estágio 5).
**Revisão:** do Guardião da Pira aproveita o **comandante humano de espada
ígnea** e, como material narrativo a confirmar, o cavaleiro de armadura
queimada que guarda a entrada do núcleo **por dever, não por maldade** —
na narrativa antiga ele tenta poupar os heróis ("O que espera lá embaixo
não é um rei. Reis podem ser mortos."). Esse tom é **PENDENTE** do autor:
se ele é tenente de Drácula, guardião do ritual de Lúcifer ou alguém
tentando impedir a descida por piedade muda diálogos e o fim da luta, não a
mecânica de duelo abaixo.

### Leitura visual

- Cavaleiro humano alto de armadura queimada e enegrecida em desenho
  gótico à mão, espada longa cuja lâmina acende em brasas quando ele ataca,
  capa de cinzas; o rosto aparece (ele é humano, não monstro) — cicatriz de
  queimadura e olhar cansado são a leitura. Dano localizado: a armadura
  racha e as brasas da espada apagam conforme ele cansa.
- Arena: entrada do núcleo (cavernas de cinzas ou campos de lava — um dos
  2 cenários do Estágio 4, alocação **PENDENTE**), com uma pira central que
  é cenário e relógio visual: a chama sobe a cada fase da luta. A pira
  **não** cura nem buffa sem decisão do autor (era o conceito antigo).

### Mecânica central — o duelo da porta

O duelo humano mais exigente do jogo até aqui: ele lê o jogador e pune
repetição, sem truque de cenário além da pira como marca de fase:

1. **Espada ígnea com estados:** fria (duelo normal) e acesa (após ele
   passar a lâmina pela pira ou após stagger — telegrafado): acesa, os
   cortes deixam rastro de fogo no chão por instantes (zonas marcadas) e
   ele ganha a estocada ígnea. **Esmagamento (baixo)** no rastro apaga o
   fogo do chão; esperar também apaga (duração em dado).
2. **Leitura do jogador (PROPOSTA a validar):** se o jogador repetir o
   mesmo golpe direcional 3 vezes seguidas, ele bloqueia a quarta e
   contra-ataca (telegrafia do bloqueio: espada cruza e as brasas acendem).
   Ensina a variação que o combo de 200–300 hits pede, sem decay de janela.
   Se o autor achar punição demais, cai sem quebrar o resto da ficha.
3. **Investida (frente)** dele atravessa a arena em linha de fogo;
   **lançador (cima)** interrompe o acender da espada; **esquiva perfeita**
   na estocada ígnea deixa a lâmina cravada no chão — janela longa.
4. **Sem invocação** nesta revisão (proposta): ele guarda a porta sozinho,
   como a Besta Primordial caça sozinha. **PENDENTE** confirmar — se o
   autor quiser, Demônios Menores (≤2/≤4, fase B) são a invocação natural
   do estágio.

### Fases da luta (65/35%)

- **Fase A (100–65%):** duelo de espada fria, cortes e avanço; ele acende a
  espada uma vez para ensinar o estado aceso e o rastro no chão.
- **Fase B (65–35%):** espada acesa na maior parte do tempo; acrescenta
  estocada ígnea e investida de fogo; a chama da pira sobe. É aqui que a
  leitura de repetição (se aprovada) entra.
- **Fase C (abaixo de 35%):** a espada apaga de vez e ele luta só com o
  homem que restou: mais rápido, sequências longas, última abertura sempre
  punível. **PENDENTE** do autor o desfecho: ele morre guardando a porta,
  rende-se e abre o caminho, ou é poupado — a mecânica termina na janela
  final; o que acontece depois é narrativa dele.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Corte de guarda | Espada recua e as brasas respiram, 0,55 s | 25 (~11% do herói da época) | Esquiva e punir; variar o golpe de resposta |
| Acender a espada | Passa a lâmina pela pira, faíscas sobem, 0,80 s | Sem dano; entra no estado aceso | Lançador (cima) interrompe; ou poção segura aqui |
| Rastro de fogo (acesa) | Cortes deixam linha acesa no chão, marca prévia do arco | 12/s sobre o rastro | Esmagamento (baixo) apaga o trecho; lutar fora da linha |
| Estocada ígnea (B+) | Ponta da espada concentra a chama, 0,75 s | 38 (~17%) em linha | Esquiva lateral/perfeita: lâmina crava no chão (janela 2,5 s) |
| Investida de fogo (B+) | Agacha e a capa de cinzas levanta, 0,70 s | 32 em linha + rastro | Esquiva lateral; não ficar na linha do rastro |
| Sequência final (C) | Espada apagada, postura baixa, respiração audível, 0,60 s | 24 por corte, 4 cortes | Esquivar a sequência; punir após o quarto |

### Janelas, recursos e números

- Janelas principais: lâmina cravada após esquiva perfeita da estocada
  (2,5 s), acender interrompido (stagger 1,8 s) e após a sequência final
  (2,0 s).
- **Aura/slots:** Slot 2 atravessa o rastro de fogo; Slot 3 interrompe o
  acender à distância; Slot 1 é controle de espaço, não necessidade.
  Ultimate rende na lâmina cravada. Nenhuma aura é fraqueza dele — nem a
  azul do Roderick contra o fogo, sem palavra do autor (**PENDENTE**).
- **Poção:** segura enquanto ele acende a espada e após a lâmina cravada;
  nunca sobre o rastro de fogo.
- **HP (cálculo hits×HP):** 5.100, alvo de 205 s, ~195 hits contados,
  mult 2,88, uptime 35% — o comandante humano mais longo, como pede a
  porta do estágio final. Resistência a lançamento: parcial (interrompe
  acender, não sustenta juggle; regra única **PENDENTE**).

### Animações necessárias (~8)

Entrada diante da pira, de costas para a porta; idle de guarda com a espada
apoiada; andar/avançar de duelista; cortes frio e aceso (rastro desenhado);
acender a espada na pira; estocada ígnea e lâmina cravada; bloqueio de
leitura (se aprovado); dano localizado (armadura rachando, brasas apagando);
morte/desfecho conforme decisão do autor — a pira apaga ou a porta se abre.

### Critérios de aceite (Antigravity)

- [ ] Estados da espada (fria/acesa/apagada) legíveis por forma + som, sem
      depender só da cor do fogo; rastro sempre marcado antes de queimar.
- [ ] Leitura de repetição, se aprovada, sempre telegrafada no bloqueio e
      nunca pune variação legítima de combo; desligável em dado.
- [ ] Esquiva perfeita da estocada gera slow-mo e janela de forma
      consistente; luta vencível sem Ultimate e sem aura específica.
- [ ] Duração ~205 s (±20%) no playtest de referência; 60 fps com pira e
      rastros no aparelho de referência (**PENDENTE**: qual aparelho).

---

## Perguntas abertas ao autor (decisões que esta revisão não inventou)

1. **Cavaleiro Amaldiçoado:** o que há sob o elmo e como a luta termina —
   ele agradece por ser libertado, ataca uma última vez ou desaba vazio?
   Quem o amaldiçoou (Drácula, o ritual, o próprio castelo)? Ele comanda
   os Servos Amaldiçoados ou a maldição os chama?
2. **Senhor do Castelo:** vale a mecânica de comando (portões/armadilhas/
   soldados) sem cura? A variante de reparo limitado entra ou não? E a
   carta de ordens selada da narrativa antiga (nota musical invertida):
   manter, adaptar ou descartar? Ele serve a Drácula sabendo, ou cumpre
   ordens de uma voz que nunca viu?
3. **Senhor do Submundo:** ele guarda a porta por dever/piedade (tom da
   narrativa antiga), é tenente de Drácula ou guardião do ritual? Morre,
   rende-se ou é poupado? Luta sozinho ou invoca Demônios Menores?
4. **Fraqueza por aura** em alguma das três lutas (ex.: aura azul contra a
   espada ígnea) ou vale nenhuma aura obrigatória/premiada?
5. **Herói de cada luta** (80/90/120): quem está jogável nessas fases
   depende de quando Roderick/Morgana/Calenor/Borin entram.
6. **Mecânicas de leitura do jogador** (bloqueio de repetição no Senhor do
   Submundo; maldição que refaz peça no Cavaleiro): o nível de punição
   está certo ou é frustração demais?
7. **Regra única de lançamento em chefões humanos** (parcial nas fichas
   acima) e **slow-mo** (gatilhos/duração) seguem pendentes como nas
   fichas 100–140.

## Antes de virar dado (checklist)

- [ ] Preencher `chefoes.csv`: `cavaleiro_amaldicoado` HP 3.250,
      limiares 0,65|0,35, invocação `servo_amaldicoado` 2/4/1,8 (se
      aprovada); `senhor_do_castelo` HP 3.650, limiares 0,65|0,35,
      invocação `soldado_corrompido` 2/4/1,8; `senhor_do_submundo` HP
      5.100, limiares 0,65|0,35, invocação vazia (proposta). Status segue
      `pendente` até o autor aprovar — HP fechado não torna chefão completo.
- [ ] Conferir contra a arte 4-por-imagem e as pastas de animação de chefão
      já criadas (cavaleiro-amaldicoado, senhor-do-castelo,
      senhor-do-submundo; ~8 movimentos cada).
- [ ] Playtest medindo duração/uptime/hits contra as metas do cálculo
      (175/185/205 s); ajustar só HP na primeira iteração.
