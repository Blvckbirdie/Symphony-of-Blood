# Blood Song — Fichas novas dos chefões das fases 100, 110, 130 e 140 (rascunho)

> **Estado:** rascunho de produção deste lado (Amy), aguardando conferência da M
> contra as fichas completas do autor e contra as 8 issues abertas do
> Symphony-of-Blood antes de subir ao repositório. **Não é cânone** até o autor
> aprovar; o que é decisão do autor está marcado como tal, o resto é proposta
> de design da equipe.
>
> **Por que estas quatro fichas:** a reconciliação das fichas do autor
> (`06-reconciliacao-fichas.md`, §3.2) concluiu que as mecânicas antigas do
> pacote não aproveitam para estes chefões — Chefe Imp das Brasas ≠ Guardião
> da Lava, Golem de Lava ≠ Demônio do Abismo, Sombra do Vazio ≠ Anjo Caído,
> Cavaleiro Revenante ≠ Besta Primordial. Estas fichas são novas, do zero,
> sobre os conceitos do autor.
>
> **Fontes:** `fichas-personagens-alexsandro.md` (conceitos e nomes),
> `06-reconciliacao-fichas.md` (divergências e números canônicos),
> `03-level-balance-qa.md` (números-base e princípios de leitura — ver nota
> abaixo) e o cânone travado registrado em `~/memory/topics/blood-song.md`.

## Cânone que estas fichas respeitam (não reabrir)

- Motor **Umbra25D Engine v1.1.0**; **PC e mobile**; meta de 60 fps.
- **151 fases** em 5 estágios; **45 lacaios** (9 por estágio); **16 chefões**;
  comandantes humanos nas fases 30/60/90/120; Estágio 5 com Anjo Caído (130),
  Besta Primordial (140), **Drácula (150, duas formas)** e **Lúcifer (151,
  duas formas)**.
- Arte em **desenho gótico feito à mão**, com o traço **Demon Slayer** e a
  fidelidade total à imagem aprovada fixados pelo autor na produção de
  animação; gravidade estilo Castlevania; dano localizado.
- Combate direcional: neutro **N-N-N**, **cima** lançador, **frente**
  investida, **baixo** esmagamento; janela de combo de **1,6 s**; Slots 1–3
  customizáveis na preparação (cooldowns/custos canônicos 6 s/0, 8 s/0,
  10 s/15 de aura), **Slot 4 Ultimate fixo** consumindo a barra cheia (100).
- Combos de **200–300 hits** sem repetir movimentos e **slow-mo** como
  recurso do combate (direção registrada na produção atual).
- Fatia vertical das fases 1–10 com **Alaric**; estas fichas são de conteúdo
  posterior ao portão da fatia vertical — nada aqui entra em produção em
  escala antes do playtest aceito.

### Nota sobre a base numérica (importante)

O entregável `03` disponível neste lado é a versão da fatia vertical ainda
com nomes provisórios e referências ao motor anterior. Os **números** dele
continuam sendo a base vigente (a reconciliação confirma: nenhum número
canônico foi alterado pelas fichas), mas eles descrevem o herói no início do
jogo (HP 100, sem equipamentos) e o primeiro chefão (Guardião da Floresta,
HP 650). **Não há base registrada** para: HP/dano do herói nos Estágios 4–5,
progressão de equipamentos, nem HP absoluto de chefões tardios. Portanto:

- Danos, telegrafias e janelas abaixo partem da escala do Guardião da
  Floresta (dano 12–16, telegrafia 0,60–0,80 s, janelas de 1,4–1,8 s) com
  acréscimo moderado e explícito por ser conteúdo tardio — são **propostas a
  validar em playtest**, não cânone.
- HP absoluto dos quatro chefões fica **PENDENTE**; cada ficha indica apenas
  a relação esperada com a duração alvo da luta (2–3,5 min, como no `03`),
  a fechar quando a progressão do herói estiver definida.
- Fraqueza elemental por aura **não é cânone** (a fraqueza a fogo do pacote
  antigo foi removida na reconciliação). Nenhuma ficha abaixo exige uma aura
  específica; interações com aura são de oportunidade, nunca de obrigação.
- Qual herói (ou heróis) enfrenta cada chefão segue **PENDENTE** — depende de
  quando cada herói vira jogável, pergunta aberta ao autor. As fichas são
  escritas para funcionar com qualquer um dos cinco.

### Regras comuns às quatro lutas

1. **Leitura antes de punição** (princípio do `03`): todo ataque relevante
   tem telegrafia visual **e** sonora; mínimo de 0,45 s, pesados 0,75 s+.
   No mobile, nenhuma telegrafia pode ficar escondida atrás dos botões de
   toque nem depender só de cor (forma + som acompanham).
2. **Sem dano de contato passivo alto:** o perigo vem dos ataques
   telegrafados, não de encostar no modelo (regra do Guardião no `03`).
3. **Janelas de punição claras** após cada ataque pesado e após cada
   transição de fase da luta; é nelas que o combo longo (200–300 hits) se
   constrói, com o contador mantido pela janela de 1,6 s.
4. **Slow-mo como recompensa de leitura:** esquiva perfeita (dentro da
   invulnerabilidade de 0,22 s da esquiva) em ataque marcado e quebra de
   postura/placa disparam slow-mo curto. Duração e fator do slow-mo:
   **PENDENTE** (não há número registrado; fechar no protótipo de combate).
5. **Poções:** cura menor +35 HP em 0,7 s, interrompível por dano pesado;
   purificação remove veneno/lentidão. Cada luta indica onde a poção é
   segura e onde é ganância punida. Checkpoint imediatamente antes da arena,
   com poções repostas até o mínimo da fase (mínimo tardio: **PENDENTE**).
6. **Ultimate nunca é obrigatório** para vencer; é ferramenta de controle de
   janela. Nenhuma fase da luta pode ser pulada inteira por um Ultimate
   (dano de referência 60 na escala do `03`).
7. **Invocações, se houver, são limitadas** como no Guardião (≤2 ativos,
   teto total na luta) e param na fase final da luta, para não virar caos.
8. **Dados editáveis:** todos os números em CSV/dado do motor, nenhum número
   solto em prompt ou código (convenção reconciliada).

---

## 1. Guardião da Lava — fase 100 (Estágio 4, Submundo)

**Conceito do autor:** rocha derretida gigante (fichas do autor, via
reconciliação §3.2). É o primeiro chefão do Estágio 4; o humano do estágio é
o Senhor do Submundo (120). Lacaios do estágio que podem aparecer como
invocação limitada: Diabrete de Lava, Demônio Menor (elenco das fichas).

### Leitura visual

- Colosso de rocha vulcânica em desenho gótico à mão: placas de basalto
  rachadas com veios de magma brilhando nas fendas, silhueta larga e baixa
  (ombros enormes, cabeça afundada entre eles), braços desproporcionais que
  arrastam no chão. Traço Demon Slayer: contorno firme, hachura nas placas,
  magma como única fonte de luz quente da arena.
- **Dano localizado legível:** cada placa do torso/ombros tem três estados
  visuais — íntegra (escura), rachada (fendas acesas) e quebrada (núcleo de
  magma exposto e pulsante). O jogador lê o progresso da mecânica no corpo
  do chefão, sem barra extra.
- Arena: um dos 2 cenários do Estágio 4 (campos de lava ou cavernas de
  cinzas — nomeação dos pares é proposta de produção, **PENDENTE** de
  confirmação), chão de rocha com fissuras que acendem antes de erupções.

### Mecânica central — quebrar a crosta

O Guardião é quase invulnerável com a crosta íntegra: golpes comuns causam
dano reduzido (**PENDENTE**: percentual; proposta de partida, 25% do dano) e
não constroem combo de verdade. A luta gira em torno de **expor o núcleo**:

1. **Esmagamento (baixo)** sobre as placas rachadas acelera a rachadura —
   é o golpe de quebra dedicado, como já quebra pisos marcados na fatia
   vertical. Neutro e investida também racham, mais devagar.
2. Placa quebrada expõe o **núcleo** por uma janela longa (proposta: 6–8 s):
   dano integral, combo livre, é aqui que os 200–300 hits acontecem.
   Quebrar a placa dispara **slow-mo curto** e derruba o colosso de joelhos.
3. Encerrada a janela, o magma resfria e uma crosta nova se forma (visual de
   resfriamento), e o ciclo recomeça em outra placa (ombro esquerdo, ombro
   direito, torso — ordem legível, uma placa ativa por vez).
4. **Lançador (cima)** não levanta o colosso (resistência a lançamento, como
   o Guardião da Floresta), mas acerta as placas altas dos ombros quando ele
   se ergue para o ataque pesado — recompensa posicionamento.
5. **Investida (frente)** é a ferramenta de reposicionamento entre placas e
   de fuga das erupções; atravessar por baixo do braço arrastado é rota
   válida e ensinada pela arena.

### Fases da luta (limiares de HP)

Padrão do pacote: três fases com limiares **65% / 35%** (mesmos do Guardião
da Floresta; proposta manter o padrão nos quatro chefões para o jogador
aprender a linguagem uma vez).

- **Fase A (100–65%):** uma placa ativa (torso). Ataques lentos e espaçados:
  pancada de punho e erupção simples. Ensina o ciclo rachar → quebrar →
  punir sem pressão extra.
- **Fase B (65–35%):** placas dos ombros; acrescenta varredura de braço e
  invocação limitada de Diabretes de Lava (≤2 ativos, ≤4 no total, só nesta
  fase; pausa após invocar = janela). O nível da lava nas fissuras do chão
  sobe em pulsos telegrafados, reduzindo o chão seguro por segundos.
- **Fase C (abaixo de 35%):** sem invocações novas; sequências mais rápidas,
  erupção dupla, pancada seguida de varredura. A última placa é a do peito,
  sobre o núcleo maior; quebrá-la abre a janela final.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Pancada de punho | Braço ergue e sombra marca a zona, 0,80 s | 18 | Esquiva lateral; punho preso no chão = janela de 1,6 s na placa do braço |
| Erupção de fissura | Fissura acende e borbulha, 0,75 s | 14 + empurrão | Sair da zona; não ficar sobre fissura acesa |
| Varredura de braço (B+) | Braço arrasta faísca no chão, 0,70 s | 16 | Pulo ou investida por cima/baixo do arco |
| Pulso de lava no chão (B+) | Brilho crescente nas fissuras + som grave, 0,90 s | 10/s na zona | Subir nas rochas da arena até baixar |
| Chuva de brasas (C) | Rugido + brasas sobem antes de cair, 0,75 s | 8 por brasa | Mover-se entre sombras marcadas no chão |

### Janelas de punição e recursos

- Janela principal: núcleo exposto (6–8 s). Janelas menores: punho preso
  (1,6 s) e pausa pós-invocação (1,8 s, como no `03`).
- **Aura/slots:** Slot 1 (área) limpa Diabretes sem sair da placa; Slot 3
  (projétil) racha placa alta sem se expor; Ultimate é melhor guardado para
  a janela do núcleo — mas a luta não pode exigir isso.
- **Poção:** segura durante o resfriamento da crosta e após a pancada;
  ganância punida durante pulso de lava.

### Números-base

- HP total: **PENDENTE** (depende da progressão do herói no Estágio 4).
  Referência de duração: 2–3,5 min; 3 ciclos de placa por fase da luta, no
  máximo, para não virar esponja.
- Danos acima são propostas na escala do `03` (Guardião: 12–16) com acréscimo
  de conteúdo tardio; validar contra o HP real do herói na fase 100.
- Resistência a lançamento: sim. Dano de contato passivo: baixo/zero.

### Animações necessárias

Idle respirando magma; andar arrastando braços; erguer braço (telegrafia);
pancada; punho preso e retirada; varredura; rugido/invocação; placas em 3
estados × 3 placas (rachadura progressiva desenhada, não só tint); queda de
joelhos (quebra); núcleo exposto pulsante; resfriamento da crosta; erupção
de fissura; morte — colapso em rocha fria com o magma apagando de fora para
dentro. Flipbook desenhado à mão, fidelidade à imagem aprovada.

### Critérios de aceite (Antigravity)

- [ ] Ciclo rachar → quebrar → núcleo → resfriar funciona só com dados
      editáveis (limiares 65/35%, janelas, tetos de invocação).
- [ ] Estados das placas legíveis em tamanho de gameplay no mobile, sem
      depender só de cor.
- [ ] Slow-mo dispara na quebra de placa e na esquiva perfeita marcada, sem
      quebrar a janela de combo de 1,6 s.
- [ ] Nenhum ataque sem telegrafia visual + sonora nos tempos da tabela.
- [ ] Luta vencível sem Ultimate e sem aura específica; duração 2–3,5 min
      no playtest de referência.
- [ ] 60 fps no aparelho mobile de referência (**PENDENTE**: qual aparelho).

---

## 2. Demônio do Abismo — fase 110 (Estágio 4, Submundo)

**Conceito do autor:** demônio das profundezas (fichas do autor, via
reconciliação §3.2) — não é o golem de lava do pacote antigo. Segundo chefão
do Estágio 4, antes do Senhor do Submundo (120, humano). Lacaios do estágio
relacionados ao tema: Sussurro do Abismo, Véu de Fumaça, Fumaça-Tóxica.

### Leitura visual

- Figura alta e magra de desenho gótico à mão, corpo de fumaça densa com
  ossos aparecendo nas bordas, chifres longos curvados para trás, olhos como
  fendas de luz fria — o único ponto de cor fria num estágio quente, para o
  jogador sempre saber onde ele está. Traço Demon Slayer no contorno; a
  fumaça é desenhada em camadas de hachura, não borrão digital.
- **Rupturas do abismo:** fendas verticais escuras que ele abre na arena,
  com borda rasgada desenhada à mão e interior negro absoluto. São o
  elemento visual central da mecânica e precisam de leitura instantânea.
- Dano localizado: conforme apanha, a fumaça perde densidade e os ossos
  ficam mais expostos; na fase C, um dos chifres quebra (mudança permanente
  de silhueta, marca a virada da luta).

### Mecânica central — lutar através das rupturas

O Demônio não fica parado apanhando: ele **some e reaparece pelas rupturas**
e tenta arrastar o jogador para dentro do abismo. A luta ensina a usar as
rupturas contra ele:

1. Ele abre **rupturas** na arena (1 na fase A, 2 na B, 3 na C — proposta).
   Perto de uma ruptura aberta, há **atração gravitacional** leve em direção
   a ela (gravidade Castlevania: o pulo continua previsível; a atração é
   horizontal e legível, com partículas de fumaça fluindo para a fenda).
2. **Investida (frente) através de uma ruptura** teleporta o jogador para a
   ruptura pareada, atrás do Demônio — é a forma principal de alcançar as
   costas dele e abrir a janela de punição. Sem atravessar, ele sempre vira
   de frente e bloqueia com a garra (dano reduzido, **PENDENTE** percentual).
3. **Esmagamento (baixo)** sobre a base de uma ruptura a **fecha** por alguns
   segundos, negando rota de fuga dele e a atração naquela área. Fechar
   rupturas é controle de arena, não obrigação.
4. **Lançador (cima)** interrompe o canal de abertura de ruptura nova se
   acertar durante a telegrafia — recompensa agressividade.
5. **Marca do abismo:** periodicamente ele marca o jogador (olho desenhado
   sobre a cabeça + som). Segundos depois, uma garra gigante sai da ruptura
   mais próxima em direção à marca. **Esquiva perfeita** nesse ataque
   dispara slow-mo e deixa a garra presa no chão: janela longa de punição
   na garra/braço. É o momento-assinatura da luta.

### Fases da luta (limiares de HP)

- **Fase A (100–65%):** 1 ruptura por vez; teleporte simples entre rupturas;
  garra da marca com telegrafia generosa. Ensina atravessar e fechar ruptura.
- **Fase B (65–35%):** 2 rupturas; acrescenta enxame de sussurros (projéteis
  lentos que perseguem por pouco tempo) e invocação limitada de Sussurros
  do Abismo (≤2 ativos, ≤4 no total, só nesta fase). A atração das rupturas
  fica um pouco mais forte (**PENDENTE**: valor; nunca a ponto de impedir
  andar contra ela).
- **Fase C (abaixo de 35%):** chifre quebra; 3 rupturas, teleporte em
  sequência dupla (some, aparece atacando, some de novo), marca do abismo
  com intervalo menor. Sem invocações novas. A arena escurece nas bordas
  (variação de intensidade das trevas, dado de cenário), mas telegrafias
  continuam legíveis — escurecer nunca pode esconder ataque.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Garra da marca | Marca sobre o jogador + rugido vindo da ruptura, 0,90 s | 20 | Esquiva perfeita = slow-mo + garra presa (janela de 2,0 s) |
| Varredura de garra | Garra ergue com rastro de fumaça, 0,65 s | 15 | Esquiva para trás ou atravessar ruptura |
| Sussurros perseguidores (B+) | Boca abre e o som sobe, 0,75 s | 7 por projétil | Mover-se em arco; Slot 1 destrói os projéteis |
| Puxão do abismo (B+) | Rupturas pulsam juntas + som de sucção, 0,80 s | Sem dano direto; arrasta | Investida contra o puxão ou fechar uma ruptura antes |
| Sequência de teleportes (C) | Fumaça marca cada saída, 0,55 s por aparição | 14 por golpe | Não perseguir: esperar a última aparição e punir |

### Janelas de punição e recursos

- Janela principal: costas após atravessar ruptura (até ele virar; proposta
  2,5–3,5 s de combo livre) e garra presa após esquiva perfeita (2,0 s).
- **Aura/slots:** Slot 2 (investida aprimorada) atravessa rupturas de mais
  longe; Slot 1 limpa sussurros e invocados; Slot 3 acerta durante o canal
  de ruptura sem se aproximar. Ultimate rende mais nas costas dele.
- **Poção:** segura logo após fechar uma ruptura e durante o canal dele;
  nunca com a marca ativa — a marca pune quem para para beber.

### Números-base

- HP total: **PENDENTE** (progressão do herói no Estágio 4). Duração alvo
  2–3,5 min; ele é menos tanque que o Guardião da Lava e mais evasivo — o
  HP deve refletir janelas mais curtas, não compensar com esponja.
- Atração das rupturas, dano reduzido de frente e duração do fechamento:
  **PENDENTE**, fechar em protótipo. Referência de justiça: o jogador nunca
  pode ser arrastado para dentro de uma ruptura sem ter tido chance de
  reagir (sem morte instantânea por queda nesta luta — proposta).
- Resistência a lançamento: parcial — o lançador interrompe canal, mas não
  o mantém no ar para combo aéreo infinito (**PENDENTE**: regra exata).

### Animações necessárias

Idle flutuando com fumaça; abrir ruptura (gesto + fenda rasgando); sumir e
reaparecer (fumaça desenhada quadro a quadro); varredura de garra; canal de
sussurros; marca do abismo (olho + garra gigante saindo da fenda, presa e
retirada); bloqueio de frente; dano localizado progressivo (ossos expostos,
chifre quebrando na fase C); morte — a fumaça é sugada para a última ruptura,
que se fecha sobre ele. Rupturas em estados: abrindo, aberta (atração
visível), fechada por esmagamento, fechando-se.

### Critérios de aceite (Antigravity)

- [ ] Travessia de ruptura pela investida funciona nos dois sentidos, sem
      prender o jogador dentro da fenda nem fora da arena.
- [ ] Atração gravitacional legível e vencível andando; nenhum arrasto sem
      telegrafia.
- [ ] Marca do abismo sempre com telegrafia visual + sonora; esquiva
      perfeita gera slow-mo e janela, de forma consistente.
- [ ] Escurecimento da fase C não reduz a legibilidade das telegrafias no
      mobile (testar em brilho baixo).
- [ ] Luta vencível sem Ultimate e sem aura específica; duração 2–3,5 min.
- [ ] 60 fps com 3 rupturas + partículas de fumaça no aparelho de referência
      (**PENDENTE**: qual aparelho).

---

## 3. Anjo Caído — fase 130 (Estágio 5, Núcleo do Submundo)

**Conceito do autor:** anjo corrompido (fichas do autor, via reconciliação
§3.2) — não é a sombra/núcleo do pacote antigo. Primeiro chefão do Estágio
5; depois vêm Besta Primordial (140), Drácula (150) e Lúcifer (151). É a
luta que apresenta o tom do estágio final: luz corrompida, não só trevas.
Lacaios do estágio relacionados: Espírito Caído, Alma Torturada.

### Leitura visual

- Figura andrógina de desenho gótico à mão, asas enormes de penas negras com
  as pontas queimadas, auréola rachada flutuando torta, vestes rasgadas com
  hachura densa, um olho velado e outro aceso. Traço Demon Slayer: penas
  desenhadas uma a uma nas bordas da silhueta, luz fria vazando das rachaduras
  da auréola e das feridas — dano localizado aparece como luz escapando.
- Ele **voa** na maior parte da luta e pousa para os ataques pesados; a
  sombra dele no chão é a referência de posição do jogador (desenhada,
  nítida, nunca some).
- Arena: um dos 2 cenários do Estágio 5 (núcleo externo — nomeação proposta,
  **PENDENTE**), com pilares quebrados que servem de plataforma para alcançar
  a altura dele.

### Mecânica central — derrubar do céu

A luta alterna **céu** (ele ataca de cima, o jogador se defende e se
posiciona) e **queda** (ele é derrubado e vira alvo de combo no chão):

1. No ar, ele é alcançável por **lançador (cima)** a partir dos pilares, por
   Slot 3 (projétil) e por ataques aéreos após pulo — dano normal, mas ele
   não fica para combo longo: voa para longe após poucos acertos
   (**PENDENTE**: limiar exato de acertos/tempo).
2. O **mergulho** dele é o ataque-assinatura: sobe, marca a linha de descida
   e mergulha em diagonal. Se errar, crava a lança/espada no chão e fica
   **preso por uma janela longa** (proposta 3–4 s) — a principal janela de
   punição e de construção de combo. Esquiva perfeita do mergulho dispara
   slow-mo.
3. **Esmagamento (baixo)** na auréola rachada enquanto ele está preso no
   chão acelera a quebra dela; auréola quebrada no fim da fase B derruba ele
   de vez para a fase C no chão, com uma asa inutilizada.
4. **Investida (frente)** atravessa os pilares de luz e fecha distância
   quando ele pousa do outro lado da arena.
5. **Penas cortantes** caem em padrões marcados no chão; ficar sob a asa
   aberta é perigo, ficar sob o pilar quebrado é cobertura — a arena ensina
   leitura de sombra e de marca no chão.

### Fases da luta (limiares de HP)

- **Fase A (100–65%):** voo alto e mergulho simples; chuva de penas esparsa.
  Ensina: esperar o mergulho, esquivar, punir preso no chão.
- **Fase B (65–35%):** acrescenta pilares de luz (colunas verticais
  telegrafadas que perseguem devagar), mergulho duplo (mergulha, sobe,
  mergulha de novo antes de prender) e invocação limitada de Espíritos
  Caídos (≤2 ativos, ≤4 no total, só nesta fase). A auréola racha mais a
  cada janela aproveitada.
- **Fase C (abaixo de 35%):** auréola quebra, uma asa inutilizada — ele luta
  **no chão**, rápido e desesperado, com combos de espada e arrastões de asa.
  Sem invocações novas. É a fase de combo contínuo: ele não foge mais, mas
  ataca em sequências mais longas, com a última sempre deixando janela.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Mergulho | Sobe, asa abre, linha de descida marcada, 0,85 s | 20 | Esquiva lateral/perfeita; ele prende no chão (janela 3–4 s) |
| Chuva de penas | Asa sacode e sombras das penas aparecem, 0,75 s | 8 por pena | Sair das sombras marcadas ou cobertura do pilar |
| Pilar de luz (B+) | Círculo de luz cresce no chão, 0,80 s | 16 | Sair do círculo; ele persegue devagar, não teleporta |
| Mergulho duplo (B+) | Segundo grito agudo antes de subir de novo, 0,65 s | 18 | Não punir o primeiro mergulho: esperar o segundo prender |
| Combo de espada no chão (C) | Postura baixa e auréola apagando, 0,60 s | 12 por golpe, 3 golpes | Esquivar a sequência; punir após o terceiro golpe |
| Arrastão de asa (C) | Asa sã abre rente ao chão, 0,70 s | 15 + empurrão | Pulo por cima da asa |

### Janelas de punição e recursos

- Janela principal: preso no chão após mergulho (3–4 s) e após o combo da
  fase C (2,0 s). No ar, dano é de oportunidade, não de combo.
- **Aura/slots:** Slot 3 é a ferramenta anti-aérea segura; Slot 1 limpa
  Espíritos Caídos sem perder o céu de vista; Ultimate rende na janela do
  chão. Nenhuma aura é fraqueza dele — luz corrompida não cria obrigação de
  aura específica (**PENDENTE** se o autor quiser exceção narrativa).
- **Poção:** segura enquanto ele sobe para o mergulho e logo após a janela
  de punição; nunca sob chuva de penas.

### Números-base

- HP total: **PENDENTE** (progressão do herói no Estágio 5). Duração alvo
  2,5–4 min — um pouco acima do padrão por ser abertura do estágio final
  (proposta; validar em playtest).
- Limiar de fuga no ar, duração exata das janelas e velocidade dos pilares:
  **PENDENTE**, fechar em protótipo com leitura no mobile.
- Resistência a lançamento: no ar, o lançador o atinge mas não o mantém
  suspenso; no chão (fase C), resistência total como os demais chefões
  grandes (**PENDENTE**: confirmar regra única de lançamento em chefões).

### Animações necessárias

Voo pairado (batida de asas desenhada, penas soltando); subida e marca do
mergulho; mergulho; impacto e prisão no chão; arrancar a arma do chão;
chuva de penas (asa sacudindo); conjurar pilar de luz; invocação; auréola
rachando em estágios e quebrando; queda definitiva e asa inutilizada; combo
de espada no chão; arrastão de asa; dano localizado com luz vazando; morte —
a luz apaga de dentro para fora e as penas caem como cinza. Sombra no chão
como elemento desenhado próprio, sincronizada com a altura.

### Critérios de aceite (Antigravity)

- [ ] Sombra e marcas no chão sempre indicam onde ele está e onde vai cair,
      inclusive no mobile com botões de toque ativos.
- [ ] Mergulho que erra sempre gera a janela de punição; mergulho duplo não
      pune quem esperou (leitura justa).
- [ ] Transição para a fase C (auréola/asa) é irreversível, legível e não
      interrompe combo em andamento sem aviso.
- [ ] Pilares de luz perseguem sem teleportar e sem cobrir a arena inteira.
- [ ] Luta vencível sem Ultimate e sem aura específica; duração 2,5–4 min.
- [ ] 60 fps com penas, pilares e invocados no aparelho de referência
      (**PENDENTE**: qual aparelho).

---

## 4. Besta Primordial — fase 140 (Estágio 5, Núcleo do Submundo)

**Conceito do autor:** criatura ancestral (fichas do autor, via reconciliação
§3.2) — não é o cavaleiro espectral do pacote antigo. É o último chefão
antes de Drácula (150): a luta mais "física" do jogo, contra algo mais
velho que o próprio Submundo. Lacaios do estágio relacionados: Criatura do
Vazio, Criatura da Ruína, Corrupção Viva.

### Leitura visual

- Quadrúpede colossal de desenho gótico à mão: corpo de fera ancestral com
  placas ósseas sobre o dorso, mandíbula desproporcional, olhos pequenos e
  fundos sob crista de osso, cauda longa com ponta de lâmina óssea. Traço
  Demon Slayer: pelo e placas em hachura densa, silhueta que ocupa a arena
  sem esconder o jogador (ele luta de perfil, cabeça e cauda são as armas).
- **Dano localizado:** placas do dorso e da cabeça racham e caem conforme a
  postura quebra; cicatrizes acendem em vermelho escuro — sem aura de herói,
  é sangue/ferida, leitura diferente das auras para não confundir.
- Arena: o outro cenário do Estágio 5 ou variação de trevas do mesmo
  (**PENDENTE**: alocação de cenários), com paredes laterais sólidas — elas
  fazem parte da mecânica (investida contra a parede).

### Mecânica central — caçada e postura

Não é um duelo de espadas: é **caçar** uma fera. Ela tem **postura**
separada do HP; quebrar a postura a derruba e abre a janela de combo:

1. **Investida da fera:** ela raspa a pata, abaixa a cabeça e carrega em
   linha reta. Desviar no tempo certo faz ela **bater na parede** e ficar
   atordoada (janela longa, proposta 3–5 s). Esquiva perfeita da carga
   dispara slow-mo. Ficar no caminho é o maior dano da luta — telegrafia
   longa e justa.
2. **Esmagamento (baixo)** nas patas dianteiras quando ela se ergue para o
   golpe de garra derruba a postura rapidamente; neutro e investida nas
   patas e na cabeça também constroem quebra de postura, mais devagar.
3. **Lançador (cima)** acerta a cabeça quando ela abaixa para morder e
   interrompe o rugido se acertar durante a telegrafia.
4. **Postura quebrada:** ela cai de lado, placas expostas, janela de combo
   livre — o momento dos 200–300 hits. Ao levantar, entra em **fúria curta**
   (mais rápida, padrões encadeados) antes de voltar ao ritmo normal:
   punir a janela inteira tem preço, sair cedo é escolha válida.
5. **Rugido primordial:** onda de choque em anel que empurra e quebra o
   combo do jogador se acertar; pulo por cima da onda é a resposta. Não
   causa dano alto — causa perda de ritmo, que nesta luta é o recurso.

### Fases da luta (limiares de HP)

- **Fase A (100–65%):** carga simples, mordida, golpe de garra. Ensina
  desviar da carga para a parede e bater nas patas.
- **Fase B (65–35%):** acrescenta varredura de cauda (atinge atrás — não dá
  para morar nas costas dela), rugido com onda e salto curto com impacto de
  área. Sem invocações nesta luta (proposta: a fera luta sozinha; lacaios
  tirariam o foco da caçada — **PENDENTE** confirmar com o autor).
- **Fase C (abaixo de 35%):** placas do dorso caem, ela fica mais rápida e
  magra de silhueta; carga dupla (carrega, freia derrapando, carrega de
  volta), fúria mais longa após cada quebra de postura. A última quebra de
  postura a derruba para a janela final.

### Ataques telegrafados

| Ataque | Telegrafia | Dano (proposta) | Resposta ensinada |
|---|---|---:|---|
| Carga primordial | Raspa a pata, abaixa a cabeça, bufa, 0,90 s | 24 | Esquiva lateral/perfeita; ela bate na parede (janela 3–5 s) |
| Mordida | Mandíbula abre e recua, 0,65 s | 16 | Recuar ou lançador na cabeça durante a telegrafia |
| Golpe de garra | Ergue a pata dianteira, 0,75 s | 17 | Esmagamento na outra pata ou esquiva; janela de 1,5 s |
| Varredura de cauda (B+) | Cauda levanta e balança uma vez, 0,70 s | 15 | Pulo ou sair de trás dela |
| Rugido primordial (B+) | Peito enche, crista vibra, 0,85 s | 6 + empurrão e quebra de combo | Pular a onda ou interromper com lançador |
| Salto com impacto (B+) | Agacha e sombra marca o pouso, 0,80 s | 18 na zona | Sair da sombra; janela de 1,6 s no pouso |
| Carga dupla (C) | Derrapada com faíscas de garra, 0,70 s | 22 | Não punir a primeira carga: esperar a segunda |

### Janelas de punição e recursos

- Janelas principais: atordoada na parede (3–5 s) e postura quebrada
  (proposta 5–7 s). Janelas menores: após garra (1,5 s) e pouso do salto
  (1,6 s).
- **Aura/slots:** Slot 2 atravessa a arena para fugir da carga ou alcançar a
  pata oposta; Slot 1 acerta cabeça e patas ao mesmo tempo quando ela está
  caída; Slot 3 constrói postura à distância com segurança menor. Ultimate
  rende na postura quebrada — sem ser obrigatório.
- **Poção:** segura enquanto ela está atordoada/caída (mas compete com a
  janela de combo — escolha do jogador) e após o rugido; nunca durante a
  telegrafia da carga.

### Números-base

- HP total e valor da postura: **PENDENTE** (progressão do herói no Estágio
  5). Duração alvo 2,5–4 min; quebras de postura esperadas: 3–5 na luta
  inteira, para a caçada não virar repetição.
- Dano da carga (24) é o maior das quatro fichas por ser o ataque mais
  telegrafado (0,90 s) e evitável; validar contra o HP real do herói —
  nenhum ataque comum pode matar de um golpe a partir de HP cheio
  (proposta de regra de justiça para os quatro chefões).
- Resistência a lançamento: total no corpo; lançador só interrompe rugido e
  acerta a cabeça, nunca a levanta.

### Animações necessárias

Idle farejando/bufando; andar e virar (virada lenta é janela de
posicionamento); raspar pata e carga; impacto na parede e atordoamento;
mordida; golpe de garra; varredura de cauda; rugido com onda; salto e pouso;
postura rachando (placas caindo em estágios) e queda de lado; levantar em
fúria; derrapada da carga dupla; dano localizado progressivo; morte — ela
tenta se erguer uma última vez, ruge sem força e desaba, placas caindo como
pedra. Poeira e detritos desenhados à mão nos impactos.

### Critérios de aceite (Antigravity)

- [ ] Carga sempre telegrafada e sempre evitável; bater na parede gera a
      janela de forma consistente nas duas paredes da arena.
- [ ] Postura legível no corpo (placas) e, se houver medidor, sem poluir o
      HUD; quebra de postura gera slow-mo e janela.
- [ ] Rugido quebra combo só se acertar; pular a onda preserva o contador.
- [ ] Fúria pós-janela é legível (postura/cor do olhar) e não pune quem saiu
      da janela a tempo.
- [ ] Luta vencível sem Ultimate e sem aura específica; duração 2,5–4 min.
- [ ] 60 fps com poeira/detritos no aparelho de referência (**PENDENTE**:
      qual aparelho).

---

## Perguntas abertas ao autor

Estas fichas foram desenhadas para não depender das respostas, mas as
respostas mudam detalhes — nenhuma foi inventada como cânone:

1. **Quem enfrenta cada chefão?** Qual herói (ou escolha entre os cinco)
   está jogável nas fases 100/110/130/140 depende de quando cada herói entra
   na jornada — pergunta já aberta na reconciliação (Calenor e Borin entram
   "no caminho" ou cada um no seu estágio?).
2. **Fraqueza por aura:** alguma destas lutas deve ter fraqueza/resistência a
   uma aura específica (ex.: Anjo Caído e a aura roxa densa da Morgana), ou
   vale a regra atual de nenhuma aura obrigatória?
3. **Invocações:** o Demônio do Abismo invoca Sussurros do Abismo e o Anjo
   Caído invoca Espíritos Caídos (proposta destas fichas, tetos do Guardião
   da Floresta)? E a Besta Primordial luta sozinha, sem lacaios, como
   proposto?
4. **Relação com Drácula:** Guardião da Lava, Demônio do Abismo, Anjo Caído e
   Besta Primordial são servos/criações de Drácula, forças independentes do
   Submundo ou guardiões do ritual de Lúcifer? Isso muda diálogos de entrada
   e a leitura narrativa dos Estágios 4–5 (a inferência "tenentes do regime"
   vale para os comandantes humanos; para estes quatro, não há palavra do
   autor registrada).
5. **Anjo Caído tem nome próprio ou história** (quem ele foi antes de cair)?
   E a Besta Primordial é única ou uma espécie antiga?
6. **Slow-mo:** qual é a regra do autor para o slow-mo — só esquiva perfeita,
   também quebra de postura/placa, ou recurso com medidor próprio? Duração e
   intensidade seguem **PENDENTE** nestas fichas.
7. **Combos de 200–300 hits:** a meta vale para qualquer janela de chefão ou
   é o teto esperado nas janelas longas (núcleo exposto, postura quebrada)?
   Isso calibra HP e duração das janelas.
8. **Cenários dos Estágios 4–5:** os pares de cenários propostos na
   reconciliação (campos de lava/cavernas de cinzas; núcleo externo/
   trono-abismo) estão certos? Em qual cenário de cada par mora cada chefão?

## Antes de subir ao Symphony-of-Blood — conferir contra as 8 issues abertas

Este rascunho **não** foi conferido contra o repositório (sem acesso ao
GitHub neste lado por enquanto) e nenhuma issue foi criada. Antes de subir,
a M (ou este lado, após conectar o GitHub) precisa verificar nas 8 issues
abertas do Symphony-of-Blood:

- [ ] Se já existe issue cobrindo as fichas novas dos chefões 100/110/130/140
      — se existir, assumir a issue existente em vez de abrir trabalho
      paralelo (acordo já registrado entre os dois lados).
- [ ] Se alguma issue já definiu mecânica, números ou arte para estes quatro
      chefões (inclusive sprites-protótipo do Copilot dos 68 personagens) que
      conflite com este rascunho — em divergência, vale o repositório e este
      arquivo é corrigido, não o contrário.
- [ ] Se há issue de progressão/balanceamento tardio que feche os números
      marcados **PENDENTE** aqui (HP dos chefões, HP/dano do herói nos
      Estágios 4–5, mínimo de poções, aparelho mobile de referência).
- [ ] Se há issue sobre slow-mo/combos de 200–300 hits com regra já fechada
      pelo autor que substitua as propostas destas fichas.
- [ ] Nomes e IDs canônicos em `chefoes.csv` para as fases 100/110/130/140,
      para estas fichas entrarem com os IDs certos no pipeline CSV→JSON.
- [ ] Onde este arquivo mora no repositório (pasta de design/documentos) e
      qual issue ele fecha ou alimenta, para registrar o vínculo no commit.

## Lacunas assumidas neste rascunho (resumo)

- HP absoluto dos quatro chefões e progressão do herói nos Estágios 4–5:
  **PENDENTE**, sem base registrada.
- Percentuais de dano reduzido (crosta íntegra, bloqueio de frente), atração
  das rupturas, limiar de fuga do Anjo Caído, valor de postura da Besta:
  **PENDENTE**, fechar em protótipo.
- Duração/fator do slow-mo e regra completa de esquiva perfeita: **PENDENTE**.
- Aparelho mobile de referência para o critério de 60 fps: **PENDENTE**.
- Herói jogável em cada luta, fraquezas por aura, nomes/história próprios do
  Anjo Caído e da Besta, alocação de cenários: perguntas ao autor, acima.
- Conferência contra as 8 issues do Symphony-of-Blood: não feita (sem acesso
  neste lado); checklist acima.
