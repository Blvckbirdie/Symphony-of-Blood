# Blood Song — Fichas dos 36 lacaios dos Estágios 2–5 (proposta)

> **Estado:** proposta de produção (Frente 4 — Conteúdo), para a issue nº 6 do
> Symphony-of-Blood. **Não é cânone** até o autor aprovar. Nomes e traços de
> uma linha vêm das fichas do autor (`docs/fichas-personagens.md` no
> repositório; IDs da migração em `migracao-csv/dados/inimigos.csv`, onde os
> 36 constam como `pendente`, "só identidade; não inventar"). Não existia
> ficha mecânica prévia destes 36 no repositório (conferido em `docs/`,
> `referencias-design/` e `agentes-design/` do snapshot local) — estas são as
> primeiras, não duplicação. Arquétipos, comportamentos, números e estreias
> são **PROPOSTA** de design sobre o traço do autor; o que é decisão do
> autor está marcado **PENDENTE** e não foi inventado.
>
> **Fontes:** cânone travado (151 fases, 5 estágios, 9 lacaios/estágio = 45,
> 16 chefões, heróis Alaric/Roderick/Morgana/Calenor/Borin com auras
> vermelha/azul/roxa/verde/amarela, Umbra25D, PC e mobile, desenho gótico
> feito à mão com traço Demon Slayer e dano localizado);
> `fichas-chefoes-100-110-130-140.md` (padrão de ficha);
> `calculo-hits-hp.md` (faixas hits×HP por tier/estágio — decisão calculada
> sob delegação do autor, PR de balanceamento aguardando revisão);
> manifesto de movimentos (lacaio = 5 movimentos básicos: idle, andar,
> atacar, dano, morte).

## Regras comuns (valem para as 36 fichas)

1. **Leitura antes de punição:** todo ataque tem telegrafia visual **e**
   sonora; mínimo de 0,45 s, pesados 0,75 s+. No mobile, nenhuma telegrafia
   escondida atrás dos botões de toque nem dependente só de cor (forma +
   som acompanham). Sem dano de contato passivo alto: o perigo vem do
   ataque telegrafado ou da zona marcada.
2. **Resposta casada às mecânicas do herói:** sequência de 3 cortes (N-N-N),
   lançador (cima), investida (frente), esmagamento (baixo), esquiva
   (invulnerabilidade de 0,22 s) e Slots 1–3/Ultimate. Nenhum lacaio exige
   Slot ou Ultimate; são ferramentas de oportunidade. Janela de combo de
   1,6 s é a régua: nenhum lacaio fica intocável por mais de 1,4 s seguidos
   sem oferecer outro alvo ou rota (regra de ponte do cálculo hits×HP).
3. **HP/faixa hits×HP** (`calculo-hits-hp.md` §4.1/§4.3): comum 3–5 hits
   (2–4 s), rápido/à distância 2,5–3,5 hits, suporte/controle 6–8 hits
   (4–7 s), elite 11–15 hits (8–14 s em janelas). HP de cada ficha é
   proposta dentro da faixa do estágio (mult do meio do estágio); dano do
   lacaio segue a régua do cálculo (comum ~7% do HP do herói da época,
   pesado de elite ~16%, assinatura nunca mata de um golpe a partir de HP
   cheio). Recalibrar só HP após playtest, pela fórmula do cálculo.
4. **IA padrão:** patrulha/espera → percepção → perseguição/posicionamento →
   ataque telegrafado → recuperação punível → atordoado (esmagamento/
   quebra) → morto. Teto de ativos e peso de pressão como na fatia
   vertical (elite/tanque = 2 vagas); em grupo, no máximo 2 atacando ao
   mesmo tempo (PROPOSTA de regra de onda, a validar).
5. **5 animações básicas por lacaio** (manifesto de movimentos): idle,
   andar/deslocar, atacar (telegrafia + golpe na mesma folha), dano
   (com dano localizado progressivo), morte. Flipbook desenhado à mão,
   fidelidade à imagem aprovada, mesma proporção em todos os quadros.
   Cada ficha nomeia a variação própria de cada movimento quando ela foge
   do óbvio.
6. **Fraqueza por aura: PENDENTE.** Nenhuma ficha exige nem premia aura
   específica (a fraqueza a fogo do pacote antigo foi removida na
   reconciliação). Se o autor quiser fraquezas/resistências por aura
   (vermelha/azul/roxa/verde/amarela), elas entram depois, sem redesenhar
   o comportamento. **Herói jogável em cada estágio: PENDENTE** (quando
   Roderick/Morgana/Calenor/Borin entram) — as fichas funcionam com
   qualquer um dos cinco, dentro do envelope de DPS do cálculo.
7. **Dados editáveis:** todos os números em CSV/dado do motor
   (`inimigos.csv`: arquétipo, fase de introdução, HP, velocidade,
   percepção, cooldown, telegrafia, aura de recompensa, peso de pressão),
   nenhum número solto em prompt ou código. Velocidade/percepção/cooldown
   finos ficam para a implementação com estes valores como ponto de
   partida de playtest, não cânone.
8. **Portão:** conteúdo dos Estágios 2–5 só entra em produção em escala
   após o playtest aceito da fatia vertical (fases 1–10 com Alaric).

## Resumo por estágio (arquétipos propostos)

| Estágio | Comum/melee | Rápido/ranged | Suporte/controle | Elite |
|---|---|---|---|---|

| 2 Miragem e Deserto | Esqueleto do Deserto, Escorpião Gigante, Serpente de Areia | Vento Cortante | Ilusão Desfeita, Areia Viva, Miragem Falsa | Estátua Acordada, Guardião das Ruínas |
| 3 Castelo no Deserto | Soldado Corrompido, Gárgula Viva, Sombra do Castelo | Fantasma do Corredor, Tocha Viva | Servo Amaldiçoado, Eco do Castelo | Cavaleiro de Pedra, Escudeiro de Ferro |
| 4 Submundo Vulcânico | Demônio Menor, Criatura de Lava, Esqueleto de Fogo, Véu de Fumaça | Diabrete de Lava | Fumaça Tóxica, Sussurro do Abismo | Rocha Vulcânica Viva, Golem de Cinzas |
| 5 Núcleo do Abismo | Espírito Caído, Alma Torturada, Criatura da Ruína | — (Alma Torturada cobre o ranged) | Corrupção Viva, Criatura do Vazio, Fragmento do Mal | Sombra Primordial, Guardião do Núcleo, Demônio Maior |


---

## Estágio 2 — Miragem e Deserto

Cenários (fichas do autor): deserto de miragem; ruínas do deserto. Faixas de HP do estágio (mult 1,55, cálculo hits×HP §4.3): comum 42–70, rápido/à distância 35–49, suporte 84–113, elite 155–211.


### Ilusão Desfeita (`ilusao_desfeita`)

- **Traço do autor:** "Muda de forma para confundir o jogador". **Arquétipo (PROPOSTA):** controller (engano) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 31 (PROPOSTA).
- **Conceito:** Silhueta que nunca fecha: assume por instantes a forma de outro lacaio do estágio e se desfaz em areia e tinta quando atingida, ensinando a atacar a origem, não a cópia.
- **Leitura visual:** Figura alta de véu e areia em desenho gótico à mão, contorno duplo deslocado (traço Demon Slayer com linha fantasma), rosto vazio; ao mudar de forma, a silhueta nova nasce rachada, com costuras de areia caindo — a imperfeição é a leitura.
- **Comportamento/IA:** Mantém distância média, circula o jogador e, a cada cooldown, projeta uma forma falsa de um aliado presente (sem HP próprio, some ao primeiro acerto ou em 3 s). Se encurralada, desfaz-se e reaparece do outro lado uma única vez por encontro (cooldown longo).
- **HP/faixa:** 95 HP (~6,7 hits contados, tier suporte do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Forma falsa | Véu abre e a areia sobe em espiral, 0,70 s | sem dano direto | Não gastar Slot/Ultimate na cópia: sequência N-N-N rápida revela (some sem número de dano); atacar a origem pelo rastro de areia |
| Golpe desfeito | Braço alonga e racha antes de bater, 0,55 s | 10 | Esquiva lateral e punir na recuperação; lançador (cima) interrompe a mudança de forma se acertar na telegrafia |

- **Sinergia de onda:** Com Miragem Falsa forma o par do engano (nunca os dois em onda inicial); com Esqueleto do Deserto, a cópia falsa dele ensina prioridade de alvo.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: mudança de forma rachada (idle/andar já nascem instáveis).
- **Critérios de aceite:** A cópia nunca causa dano nem bloqueia projétil do Slot 3; origem sempre identificável pelo rastro de areia, sem depender só de cor. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Areia Viva (`areia_viva`)

- **Traço do autor:** "Emerge da areia para puxar o jogador para baixo". **Arquétipo (PROPOSTA):** grabber (controle de chão) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 33 (PROPOSTA).
- **Conceito:** Poça de areia que respira: mãos e boca de areia compactada tentam prender os pés, versão desértica do ensino de esmagamento da Raiz-Subterrânea, sem repetir a criatura.
- **Leitura visual:** Círculo de areia escura com ondulação desenhada em hachura, dedos longos de areia e pedras como unhas; centro mais escuro marca a zona de perigo mesmo sob luz forte do deserto.
- **Comportamento/IA:** Fica enterrada como montículo pulsante; quando o jogador entra no raio, telegrafa e agarra. Fora do raio, desloca-se enterrada devagar em direção ao jogador, deixando sulco visível.
- **HP/faixa:** 90 HP (~6,4 hits contados, tier suporte do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Agarrão de areia | Montículo pulsa, grãos saltam e som de sucção, 0,65 s | 8 + prisão curta (libertar com 2 golpes ou esquiva) | Esmagamento (baixo) sobre o montículo antes do agarrão a expõe e a atordoa; preso, N-N-N rápido nos dedos solta |
| Onda de areia | Sulco acelera em linha reta, 0,60 s | 9 + empurrão | Pulo ou investida (frente) por cima da onda; não ficar no sulco |

- **Sinergia de onda:** Com Serpente de Areia cria leitura de chão dupla (sulco lento x sulco rápido); nunca os dois agarrando ao mesmo tempo (regra de onda).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: emergir enterrada / sulco de deslocamento no atacar.
- **Critérios de aceite:** Prisão nunca encadeia com dano de outro lacaio sem janela de libertação; esmagamento sempre expõe. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Esqueleto do Deserto (`esqueleto_do_deserto`)

- **Traço do autor:** "Guerreiro antigo coberto de areia". **Arquétipo (PROPOSTA):** melee · **Tier:** comum · **Estreia (PROPOSTA):** fase 36 (PROPOSTA).
- **Conceito:** Soldado de uma guerra esquecida que se levanta da duna com cimitarra enferrujada: o corpo a corpo básico e honesto do estágio, referência de leitura para os enganos ao redor.
- **Leitura visual:** Esqueleto alto de ossos amarelados e faixas de linho apodrecido, areia escorrendo das costelas a cada passo, olhos como brasas apagadas; dano localizado: costelas e braço da arma racham antes de cair.
- **Comportamento/IA:** Patrulha curta, percebe e avança em linha reta; ataca em arco simples e, abaixo de 40% de HP, acelera o segundo golpe da sequência (leitura muda, telegrafia mantém).
- **HP/faixa:** 56 HP (~4,0 hits contados, tier comum do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Corte de cimitarra | Braço recua e a lâmina assobia, 0,50 s | 10 | Sequência N-N-N entre golpes; esquiva para trás do arco |
| Investida de areia | Agacha e arrasta o pé na areia, 0,60 s | 11 | Investida (frente) atravessa ao lado dele ou esquiva lateral; punir as costas |

- **Sinergia de onda:** Base das ondas do estágio; Ilusão Desfeita copia sua forma. Com Vento Cortante, ele segura a frente enquanto a rajada empurra.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: levantar da duna (entrada no idle).
- **Critérios de aceite:** Sequência de 2 golpes sempre com pausa punível; sem bloqueio (é o melee de referência). Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Vento Cortante (`vento_cortante`)

- **Traço do autor:** "Ser feito de poeira; ataca com rajadas". **Arquétipo (PROPOSTA):** ranged (empurrão) · **Tier:** rápido/à distância · **Estreia (PROPOSTA):** fase 38 (PROPOSTA).
- **Conceito:** Espírito de poeira que luta empurrando: não mata pelo dano, mata jogando o jogador para a areia viva, para o sulco da serpente ou para fora da plataforma.
- **Leitura visual:** Tornado baixo e magro de poeira dourada com rosto oco desenhado em espiral, partículas de areia em fitas (traço Demon Slayer); núcleo sólido pequeno no centro é o alvo legível.
- **Comportamento/IA:** Flutua à distância média, recua quando o jogador aproxima e dispara rajadas em leque; se encurralado, atravessa o jogador em rajada curta e reaparece atrás (cooldown).
- **HP/faixa:** 42 HP (~3,0 hits contados, tier rápido/à distância do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Rajada cortante | Espiral aperta e o som sobe, 0,55 s | 8 + empurrão | Investida (frente) fecha distância entre rajadas; Slot 3 (projétil) acerta o núcleo à distância |
| Travessia de poeira | Corpo achata em linha, 0,45 s | 7 ao atravessar | Esquiva lateral; lançador (cima) pega a travessia no ar |

- **Sinergia de onda:** Com Areia Viva/Serpente de Areia é o empurrão para o perigo de chão — ondas iniciais nunca combinam os três.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar em espiral (andar = deslizar).
- **Critérios de aceite:** Empurrão nunca joga em queda mortal sem telegrafia da rajada; núcleo sempre visível. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Escorpião Gigante (`escorpiao_gigante`)

- **Traço do autor:** "Cauda venenosa". **Arquétipo (PROPOSTA):** melee pesado (veneno) · **Tier:** comum · **Estreia (PROPOSTA):** fase 42 (PROPOSTA).
- **Conceito:** Predador baixo e largo cuja cauda é o ataque e o ponto fraco: ensina a ler um arco alto e a punir a cauda cravada no chão.
- **Leitura visual:** Carapaça segmentada de quitina escura com hachura densa, pinças como escudos, cauda arqueada sobre o corpo com ferrão gotejando veneno verde-escuro (sem aura de herói); dano localizado nas juntas da cauda.
- **Comportamento/IA:** Avança de lado, protege a frente com as pinças (dano frontal reduzido — PROPOSTA 50%, a validar) e ataca com a cauda por cima; após ferrão no chão, fica preso um instante.
- **HP/faixa:** 68 HP (~4,8 hits contados, tier comum do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Ferrão de cauda | Cauda ergue e o ferrão brilha com gota, 0,70 s | 12 + veneno (dano ao longo do tempo; purificação remove) | Esquiva lateral: ferrão crava no chão e abre janela na cauda; esmagamento (baixo) na cauda cravada causa dano localizado extra |
| Pinçada | Pinça abre e estala, 0,50 s | 10 | Recuar do arco curto e responder N-N-N na pinça aberta |

- **Sinergia de onda:** Com Esqueleto do Deserto forma frente dupla (pinça + cimitarra); veneno conversa com poção de purificação já existente.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: cauda arqueada respirando (idle).
- **Critérios de aceite:** Veneno nunca empilha com o de outro Escorpião além de 1 aplicação; janela da cauda cravada consistente. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Estátua Acordada (`estatua_acordada`)

- **Traço do autor:** "Pedra que se move lentamente". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 45 (PROPOSTA).
- **Conceito:** Colosso de ruína que acorda rachando: lento, enorme e quase imóvel, é a parede do estágio — o jogador decide contornar, quebrar ou gastar Ultimate.
- **Leitura visual:** Estátua de arenito de deus esquecido, rachaduras com areia vazando, um olho de pedra que abre; dano localizado: placas do peito e do braço caem em estágios, expondo núcleo de pedra clara.
- **Comportamento/IA:** Quase não persegue: gira devagar para o jogador e ataca em área ampla com cooldown longo. Conta como 2 vagas de pressão, como o Cascudo Apodrecido.
- **HP/faixa:** 185 HP (~13,1 hits contados, tier elite do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Pancada de pedra | Braço ergue e a sombra marca a zona, 0,85 s | 20 (pesado) | Esquiva para fora da sombra; braço preso no chão = janela longa; esmagamento (baixo) no braço preso racha a placa |
| Desabamento | Rachaduras soltam poeira sobre a arena, 0,80 s | 12 por bloco, zonas marcadas | Mover-se entre sombras dos blocos; Slot 1 (área) não é necessário — posicionamento resolve |

- **Sinergia de onda:** Âncora das ondas tardias do estágio; com Guardião das Ruínas nunca os dois elites juntos antes das fases finais do estágio (regra de onda PROPOSTA).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: acordar rachando (entrada no idle).
- **Critérios de aceite:** Nunca persegue além de giro lento; sombra da pancada sempre legível no mobile. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Miragem Falsa (`miragem_falsa`)

- **Traço do autor:** "Cria cópias para enganar". **Arquétipo (PROPOSTA):** controller (cópias) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 47 (PROPOSTA).
- **Conceito:** Oásis que anda: projeta cópias de si mesma e um falso refúgio, ensinando a desconfiar do cenário num estágio chamado Miragem.
- **Leitura visual:** Figura feminina de véu translúcido e água impossível, reflexo invertido sob os pés, bordas tremulando em hachura fina; a verdadeira é a única com reflexo e sombra coerentes — leitura por forma, não só cor.
- **Comportamento/IA:** Mantém distância e mantém 2 cópias ativas que imitam seus gestos com atraso; só a verdadeira causa dano. Ao apanhar, troca de lugar com uma cópia (cooldown) e as cópias se desfazem em areia.
- **HP/faixa:** 88 HP (~6,2 hits contados, tier suporte do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Dardo de miragem | As três erguem a mão juntas, 0,65 s | 9 (só o dardo verdadeiro fere; os falsos atravessam sem dano) | Ler reflexo/sombra para achar a verdadeira; Slot 1 (área) atinge as três e revela; investida (frente) fecha distância |
| Troca de lugar | Círculo de areia sob as três, 0,50 s | sem dano | Não perseguir a cópia: esperar a troca e punir a que pousa com reflexo |

- **Sinergia de onda:** Par de engano com Ilusão Desfeita (separados no início); prepara para o Demônio da Miragem (40) — se a estreia ficar depois da fase 40, inverter a ordem é decisão de level design (PENDENTE de alocação fina).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: cópias tremulando (idle).
- **Critérios de aceite:** Cópias nunca causam dano nem contam para combo/aura ao serem atingidas (evita farm). Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Serpente de Areia (`serpente_de_areia`)

- **Traço do autor:** "Serpente gigante que se move sob o solo". **Arquétipo (PROPOSTA):** ambush (chão) · **Tier:** comum · **Estreia (PROPOSTA):** fase 52 (PROPOSTA).
- **Conceito:** Tubarão da duna: só a barbatana de areia e o sulco denunciam; emerge onde o jogador parou, punindo quem fica plantado batendo.
- **Leitura visual:** Corpo longo de escamas de arenito, cabeça cega de boca circular de dentes de pedra; submersa, só o sulco e a crista de areia aparecem — dano localizado nas escamas da cabeça ao emergir.
- **Comportamento/IA:** Circula enterrada em volta do jogador e emerge em linha reta após telegrafia; na superfície, morde uma vez e mergulha de novo. Vulnerável ao emergir e ao mergulhar.
- **HP/faixa:** 62 HP (~4,4 hits contados, tier comum do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Emergência | Sulco para, areia borbulha no ponto, 0,70 s | 13 | Sair do ponto borbulhante; esmagamento (baixo) no ponto antes de emergir a atordoa na superfície (janela) |
| Mordida de superfície | Cabeça recua com boca aberta, 0,55 s | 11 | Esquiva lateral e N-N-N na cabeça; lançador (cima) acerta a cabeça erguida |

- **Sinergia de onda:** Com Vento Cortante (empurrão para o ponto de emergência) só em ondas tardias; com Areia Viva, sulcos têm velocidades distintas e legíveis.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: sulco submerso (andar enterrada).
- **Critérios de aceite:** Ponto de emergência sempre telegrafado no chão; nunca emerge sob o jogador sem o borbulhar prévio. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Guardião das Ruínas (`guardiao_das_ruinas`)

- **Traço do autor:** "Antigo protetor corrompido pelo tempo". **Arquétipo (PROPOSTA):** melee elite (duelo) · **Tier:** elite · **Estreia (PROPOSTA):** fase 55 (PROPOSTA).
- **Conceito:** O protetor que ainda guarda uma porta que não existe: duelo de lança e escudo que antecipa, em miniatura, os comandantes humanos — honra apodrecida, não monstro.
- **Leitura visual:** Guerreiro alto de armadura de bronze corroído e manto de areia, lança longa e escudo de sol rachado; dano localizado: o sol do escudo racha e o manto rasga conforme apanha.
- **Comportamento/IA:** Duelista: mantém distância de lança, bloqueia o primeiro golpe frontal de cada sequência (PROPOSTA, a validar) e contra-ataca; recua e avança com passo medido, sem correr.
- **HP/faixa:** 175 HP (~12,4 hits contados, tier elite do Estágio 2) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Estocada de lança | Lança recua e o sol do escudo acende, 0,60 s | 14 | Esquiva lateral e punir o flanco; investida (frente) após a estocada fecha antes do recuo |
| Varredura de escudo | Escudo gira baixo levantando areia, 0,65 s | 12 + empurrão | Pulo por cima da varredura ou esquiva para trás; lançador (cima) por cima do escudo quando ele abaixa |

- **Sinergia de onda:** Elite de duelo do estágio; com Esqueletos do Deserto ele é o comandante da onda (prioridade de alvo). Prepara o Sultão das Areias (60).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: postura de guarda com lança (idle).
- **Critérios de aceite:** Bloqueio frontal nunca trava a luta: flanco, lançador e esmagamento sempre têm resposta. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

---

## Estágio 3 — Castelo no Deserto

Cenários (fichas do autor): exterior e muralhas; interior do castelo. Faixas de HP do estágio (mult 2,10, cálculo hits×HP §4.3): comum 57–95, rápido/à distância 48–67, suporte 114–153, elite 210–286.


### Cavaleiro de Pedra (`cavaleiro_de_pedra`)

- **Traço do autor:** "Armadura de pedra; resistente". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 61 (PROPOSTA).
- **Conceito:** Armadura vazia de pedra que ainda faz ronda: a parede do castelo, lenta e frontal, que ensina a atacar pelas costas e a quebrar placa com esmagamento.
- **Leitura visual:** Armadura completa esculpida em pedra cinzenta com veios de areia nas juntas, elmo oco com dois pontos de luz fria; dano localizado: placas do peito e do ombro racham e caem, expondo vazio escuro.
- **Comportamento/IA:** Avança devagar em linha reta, dano frontal reduzido (PROPOSTA 50% com placa íntegra); gira lento — as costas são a janela. Conta 2 vagas de pressão.
- **HP/faixa:** 250 HP (~13,1 hits contados, tier elite do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Golpe de maça de pedra | Maça ergue com rangido, 0,80 s | 26 (pesado) | Esquiva lateral para as costas; esmagamento (baixo) nas placas rachadas acelera a quebra |
| Passo sísmico | Pé ergue e poeira marca o anel, 0,75 s | 14 + empurrão no anel | Pulo sobre o anel ou sair do raio marcado |

- **Sinergia de onda:** Âncora do interior; com Servo Amaldiçoado atrás dele, prioridade vira dilema. Não confundir com Cavaleiro Amaldiçoado (chefão 80): este é lacaio de pedra, sem maldição pessoal.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: ronda pesada (andar lento).
- **Critérios de aceite:** Giro sempre lento o bastante para alcançar as costas com investida; placa quebrada muda o dano de forma legível. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Fantasma do Corredor (`fantasma_do_corredor`)

- **Traço do autor:** "Aparece e desaparece". **Arquétipo (PROPOSTA):** fast (teleporte curto) · **Tier:** rápido/à distância · **Estreia (PROPOSTA):** fase 63 (PROPOSTA).
- **Conceito:** Servo que ainda atravessa a parede para atender um chamado que ninguém fez: aparece atrás, bate uma vez e some — leitura de som antes de imagem.
- **Leitura visual:** Figura de libré apodrecida e rosto borrado em hachura vertical, metade inferior desfeita em fumaça; ao aparecer, o contorno nasce invertido (claro) e fecha em 0,3 s — janela de leitura.
- **Comportamento/IA:** Some e reaparece a curta distância do jogador (atrás ou ao lado), ataca uma vez e some; entre aparições, o som de passos e o frio (partículas) denunciam o lado.
- **HP/faixa:** 55 HP (~2,9 hits contados, tier rápido/à distância do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Toque gelado | Sussurro + contorno invertido atrás, 0,55 s | 12 | Virar e N-N-N na aparição; Slot 1 (área) pega sem precisar mirar; esquiva para frente sai do alcance |
| Passagem pelo corpo | Ele achata e atravessa em linha, 0,45 s | 10 | Esquiva lateral; lançador (cima) na travessia |

- **Sinergia de onda:** Com Sombra do Castelo forma o par furtivo (som x escuridão); com Tocha Viva, a luz dela denuncia a aparição — sinergia do jogador, não só do inimigo.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: aparecer/desaparecer (andar = sumir e surgir).
- **Critérios de aceite:** Aparição sempre com som direcional e contorno prévio; nunca ataca no mesmo frame em que surge. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Servo Amaldiçoado (`servo_amaldicoado`)

- **Traço do autor:** "Antigo servo do castelo, agora corrompido". **Arquétipo (PROPOSTA):** support (cura/buff) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 66 (PROPOSTA).
- **Conceito:** O servo que continua servindo: carrega a bandeja, acende as velas e sustenta os outros lacaios — alvo prioritário clássico, com a tragédia de quem não escolheu ficar.
- **Leitura visual:** Homem curvado de libré rasgada e bandeja de prata com velas negras, olhos velados; dano localizado: velas apagam uma a uma conforme apanha — o jogador lê quanta 'cura' resta nele.
- **Comportamento/IA:** Fica atrás dos aliados, canaliza suporte (cura pequena em aliado ou aceleração — efeito exato PENDENTE, mesmo ponto aberto do Espírito da Árvore Morta no Estágio 1) e foge do jogador; sozinho, ataca fraco com a bandeja.
- **HP/faixa:** 130 HP (~6,8 hits contados, tier suporte do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Canal de serviço | Velas acendem juntas e o sino da bandeja toca, 0,80 s | sem dano; sustenta aliado (valor PENDENTE) | Investida (frente) ou Slot 3 (projétil) interrompe o canal; prioridade de alvo sobre o tanque que ele sustenta |
| Bandejada desesperada | Recua e ergue a bandeja, 0,50 s | 9 | N-N-N simples; ele não é ameaça sozinho |

- **Sinergia de onda:** Com Cavaleiro de Pedra/Escudeiro de Ferro cria o dilema tanque x suporte; nunca dois Servos sustentando o mesmo elite (regra de onda).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: carregar bandeja curvado (andar).
- **Critérios de aceite:** Canal sempre interrompível e com teto por encontro; cura nunca desfaz uma janela inteira de punição do jogador. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Gárgula Viva (`gargula_viva`)

- **Traço do autor:** "Desce das paredes para atacar". **Arquétipo (PROPOSTA):** ambush aéreo · **Tier:** comum · **Estreia (PROPOSTA):** fase 68 (PROPOSTA).
- **Conceito:** Estátua do telhado que desce quando o jogador passa: ensina a olhar para cima e a usar o lançador contra alvo aéreo no castelo.
- **Leitura visual:** Gárgula de pedra escura com asas membranosas rasgadas e garras longas, musgo seco nas costas; pousada, confunde-se com as estátuas do cenário — os olhos acesos denunciam (forma + som de pedra).
- **Comportamento/IA:** Empoleirada e imóvel até o jogador entrar no raio; mergulha em diagonal, bate no chão ou passa raspando e volta para a parede. Vulnerável pousada após o mergulho.
- **HP/faixa:** 78 HP (~4,1 hits contados, tier comum do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Mergulho da parede | Asas abrem e pedra range, sombra marca a diagonal, 0,70 s | 14 | Esquiva lateral; ela crava as garras no chão = janela; lançador (cima) acerta no início do mergulho |
| Rasante de garras | Grito curto e asa recolhe, 0,55 s | 12 | Agachar não existe: esquiva para frente sob a rasante ou pulo com golpe aéreo |

- **Sinergia de onda:** Com Eco do Castelo (som) a leitura vira audiovisual; prepara a Gárgula Suprema (70) em miniatura — estreia antes da fase 70 é intencional nesta proposta.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: empoleirada imóvel (idle) e voo curto (andar).
- **Critérios de aceite:** Estátuas decorativas nunca têm olhos acesos; só a viva denuncia — regra de cenário. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Sombra do Castelo (`sombra_do_castelo`)

- **Traço do autor:** "Esconde-se nos cantos escuros". **Arquétipo (PROPOSTA):** ambush (escuridão) · **Tier:** comum · **Estreia (PROPOSTA):** fase 72 (PROPOSTA).
- **Conceito:** O canto escuro que se move: só existe onde a luz não chega, e a Tocha Viva — inimiga — vira, sem querer, aliada do jogador.
- **Leitura visual:** Silhueta humana de trevas densas com bordas em hachura, olhos como fendas; na luz, desmancha em fumaça e perde corpo (vulnerável); no escuro, só os olhos e o contorno contra a parede.
- **Comportamento/IA:** Esconde-se em zonas de sombra do cenário (dado de iluminação) e ataca ao sair delas; evita áreas iluminadas e recua para o escuro ao apanhar. Se não há sombra, luta enfraquecida e lenta.
- **HP/faixa:** 72 HP (~3,8 hits contados, tier comum do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Golpe do canto | Olhos abrem no escuro e o ar esfria, 0,60 s | 13 | Atrair para a luz (perto de tocha/janela) e punir desmanchada; Slot 1 (área) pega a saída do canto |
| Agarro de trevas | Braços alongam pelo chão, 0,65 s | 11 + lentidão curta | Pulo sobre os braços; esmagamento (baixo) nos braços estendidos a expõe |

- **Sinergia de onda:** Com Tocha Viva cria leitura de luz; com Fantasma do Corredor, par furtivo. Zonas de sombra são dado de cenário, não truque visual.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: deslizar pela parede (andar).
- **Critérios de aceite:** Sempre há rota iluminada na arena; escuridão nunca esconde telegrafia (olhos + som). Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Soldado Corrompido (`soldado_corrompido`)

- **Traço do autor:** "Antigo guerreiro transformado em lacaio". **Arquétipo (PROPOSTA):** melee · **Tier:** comum · **Estreia (PROPOSTA):** fase 74 (PROPOSTA).
- **Conceito:** O soldado da guarnição que ainda cumpre ordens: espada e escudo em formação, o corpo a corpo disciplinado do castelo.
- **Leitura visual:** Soldado de armadura enferrujada com tabardo rasgado do castelo, elmo com viseira escura; dano localizado: tabardo rasga e o escudo racha antes de cair.
- **Comportamento/IA:** Avança em passo de formação, bloqueia ocasionalmente o primeiro golpe frontal (PROPOSTA) e ataca em sequência de 2 cortes; em grupo, alternam quem ataca (IA de onda, sem atacar todos juntos).
- **HP/faixa:** 84 HP (~4,4 hits contados, tier comum do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Corte duplo | Espada recua e o escudo bate no peito, 0,50 s | 13 por corte | Esquiva entre os cortes e punir; investida (frente) após o segundo corte |
| Avanço de escudo | Escudo à frente e passo pesado, 0,60 s | 11 + empurrão | Esmagamento (baixo) no escudo quebra a postura; lançador (cima) por cima do escudo |

- **Sinergia de onda:** Base das ondas do castelo; Escudeiro de Ferro é sua versão pesada; Servo Amaldiçoado os sustenta.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: marcha de formação (andar).
- **Critérios de aceite:** Em grupo, no máximo 2 atacando ao mesmo tempo (regra de pressão); bloqueio nunca em sequência infinita. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Tocha Viva (`tocha_viva`)

- **Traço do autor:** "Fogo amaldiçoado que se move". **Arquétipo (PROPOSTA):** ranged (fogo) · **Tier:** rápido/à distância · **Estreia (PROPOSTA):** fase 77 (PROPOSTA).
- **Conceito:** A chama que se soltou do suporte e anda pelo corredor acendendo o que não deve: projétil de fogo e, ao mesmo tempo, luz que denuncia sombras e fantasmas.
- **Leitura visual:** Chama alta em forma de figura encapuzada, núcleo de brasas e rosto oco no fogo, desenhada em línguas de tinta (traço Demon Slayer); apaga por partes conforme apanha (dano localizado).
- **Comportamento/IA:** Flutua à distância, dispara bolas de fogo em arco e recua; sua luz ilumina o raio ao redor (interage com Sombra do Castelo e Fantasma do Corredor). Ao morrer, apaga sem explodir (explosão seria outra criatura).
- **HP/faixa:** 58 HP (~3,0 hits contados, tier rápido/à distância do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Bola de fogo | Chama encolhe e o núcleo acende, 0,60 s | 12 + queimadura curta | Investida (frente) entre disparos; Slot 3 (projétil) troca à distância; esquiva lateral do arco |
| Língua de chama | Corpo inclina e estica, 0,50 s | 11 em cone curto | Recuar do cone e punir na recuperação; lançador (cima) se ela baixar |

- **Sinergia de onda:** Com Sombra do Castelo/Fantasma, a luz dela ajuda o jogador — decisão de onda interessante; com Servo, velas e tocha contam a mesma história.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar tremulando (andar).
- **Critérios de aceite:** Luz dela é dado de gameplay consistente (raio fixo), não só efeito visual. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Escudeiro de Ferro (`escudeiro_de_ferro`)

- **Traço do autor:** "Guerreiro pesado com escudo enorme". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 82 (PROPOSTA).
- **Conceito:** Uma porta que anda: escudo do tamanho de um homem, avanço lento e empurrão que ganha terreno — o jogador precisa de flanco, altura ou esmagamento, não de força bruta frontal.
- **Leitura visual:** Guerreiro baixo e largo atrás de escudo torre de ferro com brasão apagado, só os olhos e as botas aparecem; dano localizado: o escudo amassa e racha em estágios até partir.
- **Comportamento/IA:** Avança empurrando, dano frontal quase nulo com escudo íntegro (PROPOSTA: bloqueio frontal total até rachar); gira devagar. Conta 2 vagas de pressão.
- **HP/faixa:** 270 HP (~14,2 hits contados, tier elite do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Empurrão de escudo | Escudo inclina e as botas raspam, 0,70 s | 15 + empurrão forte | Esquiva lateral para o flanco; não ficar entre ele e a parede |
| Pancada de escudo no chão | Escudo ergue inteiro, sombra larga, 0,85 s | 24 (pesado) em área frontal | Sair da sombra; esmagamento (baixo) repetido racha o escudo; após rachar, frontal volta a funcionar |

- **Sinergia de onda:** Com Soldados Corrompidos atrás do escudo forma parede móvel; Servo atrás dele é o combo a desmontar por prioridade/flanco.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: avanço atrás do escudo (andar).
- **Critérios de aceite:** Sempre há flanco alcançável na arena; escudo rachado é leitura visual permanente. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Eco do Castelo (`eco_do_castelo`)

- **Traço do autor:** "Som que se torna físico para atacar". **Arquétipo (PROPOSTA):** controller (som) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 85 (PROPOSTA).
- **Conceito:** O grito que ficou preso nas paredes: repete o último som alto da luta como golpe, ensinando a lutar em silêncio relativo — ou a usar o eco contra os outros.
- **Leitura visual:** Figura translúcida feita de ondas desenhadas em arcos concêntricos, boca enorme e corpo de fumaça fina; cada eco que emite o deixa mais sólido e visível por instantes.
- **Comportamento/IA:** Flutua perto das paredes, grava o último golpe forte do jogador ou de aliado e o repete como onda de choque em linha; entre ecos, é quase intangível (dano reduzido — PROPOSTA) e vulnerável logo após emitir.
- **HP/faixa:** 122 HP (~6,4 hits contados, tier suporte do Estágio 3) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Eco de golpe | Arcos apertam e o som gravado volta distorcido, 0,70 s | 13 em onda linear | Esquiva lateral da linha; punir logo após emitir, quando está sólido; Slot 3 acerta à distância nesse instante |
| Grito preso | Boca abre sem som por 0,6 s e depois estoura | 10 + atordoamento curto se perto | Afastar durante o silêncio telegrafado; investida (frente) sai do raio |

- **Sinergia de onda:** Com Gárgula Viva/Fantasma torna o áudio parte da leitura; nunca dois Ecos gravando o mesmo golpe (regra de onda).
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar em arcos (andar).
- **Critérios de aceite:** Eco nunca repete Ultimate do jogador (regra de justiça); som telegrafado tem legenda visual (arcos) para acessibilidade. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

---

## Estágio 4 — Submundo Vulcânico

Cenários (fichas do autor): campos de lava; cavernas de cinzas. Faixas de HP do estágio (mult 2,70, cálculo hits×HP §4.3): comum 74–123, rápido/à distância 61–86, suporte 147–196, elite 270–368.


### Diabrete de Lava (`diabrete_de_lava`)

- **Traço do autor:** "Pequeno e rápido; ataca com fogo". **Arquétipo (PROPOSTA):** fast · **Tier:** rápido/à distância · **Estreia (PROPOSTA):** fase 91 (PROPOSTA).
- **Conceito:** Imp de brasas que corre em zigue-zague cuspindo fogo: pequeno, rápido e irritante de propósito — o alvo do Slot 1 e da leitura de trajetória.
- **Leitura visual:** Diabrete magro de pele de carvão rachada com magma nas fendas, chifres curtos e cauda de faísca; deixa pegadas de brasa que apagam — rastro legível da trajetória.
- **Comportamento/IA:** Corre em arco ao redor do jogador, cospe bolas de fogo curtas e foge quando o jogador aproxima; em grupo, alternam quem cospe. É o lacaio invocado pelo Guardião da Lava (ficha do chefão 100: ≤2 ativos, ≤4 total, fase B).
- **HP/faixa:** 72 HP (~3,0 hits contados, tier rápido/à distância do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Cuspe de fogo | Bochechas acendem e ele para de correr, 0,45 s | 13 | Slot 1 (área) quando cercado; investida (frente) fecha distância no cuspe; N-N-N rápido resolve |
| Zigue-zague de brasas | Cauda risca o chão em faísca, 0,45 s | 11 ao atravessar | Não perseguir em linha: esperar a parada do cuspe e punir |

- **Sinergia de onda:** Invocação do Guardião da Lava; com Demônio Menor forma o par agressivo do estágio. Fila de animação conhecida: um dos 9 do Estágio 4.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: correr em zigue-zague (andar).
- **Critérios de aceite:** Nunca mais de 2 cuspindo ao mesmo tempo; rastro de brasas sempre denuncia a trajetória. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Rocha Vulcânica Viva (`rocha_vulcanica_viva`)

- **Traço do autor:** "Bloco de rocha que se move". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 93 (PROPOSTA).
- **Conceito:** Bloco de basalto com pernas curtas e veios de magma: a versão lacaio da crosta do Guardião da Lava, ensinando esmagamento em placa antes do chefão.
- **Leitura visual:** Bloco maciço de rocha vulcânica com placas rachadas e magma nas fendas, olhos de brasa fundos; dano localizado em 3 estados por placa (íntegra/rachada/quebrada), como no chefão, em escala menor.
- **Comportamento/IA:** Anda devagar em direção ao jogador e rola trechos curtos; placa íntegra reduz dano (PROPOSTA 50%), placa quebrada expõe núcleo por janela curta. Conta 2 vagas de pressão.
- **HP/faixa:** 330 HP (~13,4 hits contados, tier elite do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Rolamento de rocha | Recolhe as pernas e o magma acende nas fendas, 0,75 s | 24 (pesado) em linha | Esquiva lateral da linha; bate na parede e fica atordoada = janela; esmagamento (baixo) na placa rachada quebra |
| Pancada de bloco | Inclina para trás rangendo, 0,80 s | 22 em área frontal | Sair da sombra frontal e punir o núcleo exposto após a pancada |

- **Sinergia de onda:** Prepara o Guardião da Lava (100); com Diabrete de Lava, tanque + rápido. Fila de animação conhecida: um dos 9 do Estágio 4.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: rolar curto (andar alterna passos e rolamento).
- **Critérios de aceite:** Rolamento sempre em linha telegrafada e para em parede; núcleo exposto tem janela consistente. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Demônio Menor (`demonio_menor`)

- **Traço do autor:** "Chifres e garras; agressivo". **Arquétipo (PROPOSTA):** melee · **Tier:** comum · **Estreia (PROPOSTA):** fase 96 (PROPOSTA).
- **Conceito:** O demônio de linha de frente do Submundo: garras, salto e agressividade sem truque — a referência melee do estágio, para o jogador medir os outros contra ele.
- **Leitura visual:** Demônio musculoso de pele escura e chifres curvos, garras longas e asas atrofiadas que só ajudam no salto; dano localizado: chifre racha e as asas rasgam conforme apanha.
- **Comportamento/IA:** Avança direto, alterna garra dupla e salto com garra; recua um passo após apanhar sequência completa e volta — ritmo de duelo curto.
- **HP/faixa:** 105 HP (~4,3 hits contados, tier comum do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Garra dupla | Garras cruzam e faíscam, 0,50 s | 15 por garra | Esquiva para trás do arco e N-N-N; lançador (cima) entre as garras |
| Salto com garra | Agacha e as asas abrem, sombra marca o pouso, 0,65 s | 16 na zona | Sair da sombra; punir o pouso; investida (frente) atravessa por baixo do salto |

- **Sinergia de onda:** Com Diabrete de Lava é o par agressivo; invocado em proposta pelo Guardião da Lava como alternativa (ficha 100 cita Diabrete/Demônio Menor). Fila de animação conhecida: um dos 9 do Estágio 4.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: avanço agachado (andar).
- **Critérios de aceite:** Salto sempre com sombra de pouso; sem bloqueio. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Fumaça Tóxica (`fumaca_toxica`)

- **Traço do autor:** "Nuvem que causa dano ao contato". **Arquétipo (PROPOSTA):** controller (zona) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 98 (PROPOSTA).
- **Conceito:** Nuvem que anda e envenena o ar: não persegue para bater, ocupa espaço — o jogador luta pelo chão respirável da arena.
- **Leitura visual:** Massa de fumaça esverdeada densa com olhos fundos e bordas em hachura pesada, núcleo sólido escuro no centro; a zona tóxica ao redor tem borda desenhada e partículas subindo — leitura de área, não de corpo.
- **Comportamento/IA:** Desloca-se devagar em direção ao jogador deixando zona tóxica temporária; dano por permanência na zona (não por encostar no modelo), com aviso antes do primeiro tick. Núcleo é o alvo.
- **HP/faixa:** 160 HP (~6,5 hits contados, tier suporte do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Zona tóxica | Fumaça assenta e o chão escurece em círculo, 0,70 s | 8/s dentro da zona (sair zera) | Lutar fora do círculo; Slot 3 (projétil) no núcleo à distância; investida (frente) atravessa a zona rápido se precisar |
| Sopro concentrado | Núcleo contrai e o som de sucção sobe, 0,65 s | 14 em cone + veneno curto | Esquiva lateral do cone; purificação remove o veneno |

- **Sinergia de onda:** Com Véu de Fumaça forma o par de fumaça (zona x emboscada); com Criatura de Lava, nega o chão perto dela — ondas tardias apenas.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: derivar como nuvem (andar).
- **Critérios de aceite:** Zona sempre com borda legível e primeiro tick avisado; nunca cobre a arena inteira. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Criatura de Lava (`criatura_de_lava`)

- **Traço do autor:** "Corpo feito de magma". **Arquétipo (PROPOSTA):** melee pesado (área) · **Tier:** comum · **Estreia (PROPOSTA):** fase 102 (PROPOSTA).
- **Conceito:** Magma com forma de fera que derrete o chão onde pisa: cada passo deixa poça breve, e a luta vira gestão de onde pisar.
- **Leitura visual:** Fera quadrúpede de magma líquido com crosta fina rachando a cada movimento, gotejando lava; dano localizado: a crosta engrossa e escurece conforme esfria/apanha.
- **Comportamento/IA:** Avança em linha, deixa poças de lava temporárias no caminho e ataca com mordida e sacudida de magma; poças apagam em segundos (dado, não permanente).
- **HP/faixa:** 118 HP (~4,8 hits contados, tier comum do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Mordida de magma | Cabeça recua e o magma borbulha, 0,60 s | 17 | Esquiva lateral; punir a cabeça baixa com N-N-N |
| Sacudida de lava | Corpo treme e gotas sobem antes de cair, 0,75 s | 12 por gota, zonas marcadas | Mover-se entre marcas no chão; não ficar sobre poça acesa |

- **Sinergia de onda:** Com Rocha Vulcânica Viva são os dois corpos de pedra/magma (sólido x líquido); poças + zona da Fumaça Tóxica só em onda tardia.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: derreter e reformar as patas (andar).
- **Critérios de aceite:** Poças têm duração fixa e apagam com leitura visual; nunca dano sem marca prévia. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Esqueleto de Fogo (`esqueleto_de_fogo`)

- **Traço do autor:** "Ossos em chamas". **Arquétipo (PROPOSTA):** melee · **Tier:** comum · **Estreia (PROPOSTA):** fase 104 (PROPOSTA).
- **Conceito:** Guerreiro antigo ainda queimando: espada de brasa e ossos em chamas, o melee disciplinado do Submundo — par do Esqueleto do Deserto, sem ser cópia.
- **Leitura visual:** Esqueleto alto com chamas saindo das costelas e do crânio, armadura derretida colada aos ossos; dano localizado: as chamas diminuem e os ossos enegrecem conforme apanha.
- **Comportamento/IA:** Avança em passo de formação como o Soldado Corrompido, mas troca bloqueio por sequência de 3 cortes de brasa; abaixo de 35% de HP, as chamas sobem e os cortes aceleram (telegrafia mantém).
- **HP/faixa:** 98 HP (~4,0 hits contados, tier comum do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Sequência de brasa | Espada acende em linha, 0,50 s por corte | 15 por corte | Esquiva entre cortes; punir após o terceiro; investida (frente) sai do arco |
| Estocada ígnea | Recua e a ponta da espada concentra a chama, 0,60 s | 17 em linha | Esquiva lateral da linha; lançador (cima) interrompe a concentração |

- **Sinergia de onda:** Com Demônio Menor forma frente dupla (disciplina x agressividade); com Sussurro do Abismo atrás, prioridade de alvo.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: marcha em chamas (andar).
- **Critérios de aceite:** Sequência de 3 sempre com pausa final punível; aceleração de HP baixo não reduz telegrafia abaixo de 0,45 s. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Sussurro do Abismo (`sussurro_do_abismo`)

- **Traço do autor:** "Voz que ataca a mente". **Arquétipo (PROPOSTA):** ranged (projétil perseguidor) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 107 (PROPOSTA).
- **Conceito:** Uma voz sem corpo que sussurra o nome do herói: projéteis lentos que perseguem e um sussurro que embaralha — o suporte à distância do estágio e invocação do Demônio do Abismo.
- **Leitura visual:** Boca e ouvidos flutuantes de fumaça escura com dentes de osso, sem corpo; ao sussurrar, arcos de som desenhados saem da boca — leitura visual do áudio, como no Eco do Castelo.
- **Comportamento/IA:** Mantém distância alta, dispara sussurros perseguidores lentos e recua flutuando; invocado pelo Demônio do Abismo (ficha 110: ≤2 ativos, ≤4 total, fase B).
- **HP/faixa:** 150 HP (~6,1 hits contados, tier suporte do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Sussurro perseguidor | Boca abre e o som sobe em espiral, 0,70 s | 12 por projétil, persegue pouco tempo | Mover-se em arco até o projétil expirar; Slot 1 (área) destrói projéteis; Slot 3 troca à distância |
| Nome sussurrado | Silêncio súbito e arcos fecham no jogador, 0,80 s | 10 + controles invertidos por 1,5 s (PROPOSTA — efeito a validar com o autor) | Investida (frente) sai do círculo de arcos antes de fechar; se acertar, esquiva e espera passar |

- **Sinergia de onda:** Invocação do Demônio do Abismo (110); com Véu de Fumaça/Fumaça Tóxica é o trio de fumaça/voz — separar em ondas iniciais.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar sussurrando (andar).
- **Critérios de aceite:** Inversão de controles, se aprovada, nunca durante telegrafia de outro inimigo; projétil sempre destruível. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Golem de Cinzas (`golem_de_cinzas`)

- **Traço do autor:** "Criatura feita de cinzas vulcânicas". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 112 (PROPOSTA).
- **Conceito:** Cinza compactada em forma de homem enorme que se desfaz e se refaz: bate, vira nuvem e reaparece ao lado — tanque que não se deixa encurralar.
- **Leitura visual:** Colosso de cinza cinzenta com brasas no peito e rachaduras de onde a cinza vaza como areia; dano localizado: perde massa, fica mais magro e baixo conforme apanha.
- **Comportamento/IA:** Avança devagar e bate em área; ao apanhar sequência completa, desfaz-se em cinza e se refaz a curta distância (cooldown longo) — não é teleporte livre, é fuga de tanque. Conta 2 vagas de pressão.
- **HP/faixa:** 345 HP (~14,0 hits contados, tier elite do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Pancada de cinzas | Braço ergue e cinza cai da mão, sombra marca, 0,85 s | 27 (pesado) | Esquiva para fora da sombra; janela longa com o braço no chão |
| Desfazer-se | Corpo racha inteiro e a brasa do peito apaga, 0,60 s | sem dano; reposiciona | Não gastar Ultimate na nuvem: esperar refazer (sólido) e punir; Slot 3 acerta ao refazer |

- **Sinergia de onda:** Elite do estágio junto da Rocha Vulcânica Viva (cinza x basalto); com Esqueletos de Fogo atrás, parede + frente.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: vazar cinza ao andar.
- **Critérios de aceite:** Desfazer-se tem cooldown e distância curta; nunca some durante janela de punição já aberta pelo jogador sem telegrafia. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Véu de Fumaça (`veu_de_fumaca`)

- **Traço do autor:** "Esconde-se na fumaça para atacar". **Arquétipo (PROPOSTA):** ambush (fumaça) · **Tier:** comum · **Estreia (PROPOSTA):** fase 115 (PROPOSTA).
- **Conceito:** Assassino de fumaça que só aparece no golpe: a leitura é o redemoinho no ar e o cheiro de enxofre desenhado em partículas — emboscada do Submundo.
- **Leitura visual:** Figura encapuzada de fumaça negra com adagas de osso, quase invisível parada; ao se mover, deixa redemoinho e partículas — o rastro é a telegrafia permanente.
- **Comportamento/IA:** Esconde-se em cortinas de fumaça do cenário ou na zona da Fumaça Tóxica, sai para um golpe de adaga e volta; fora da fumaça, fica visível e vulnerável por segundos.
- **HP/faixa:** 92 HP (~3,7 hits contados, tier comum do Estágio 4) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Golpe do véu | Redemoinho acelera e as adagas faíscam, 0,55 s | 16 | Virar para o redemoinho e N-N-N na saída; Slot 1 (área) pega sem mirar |
| Cortina de fumaça | Ele gira e levanta fumaça em círculo, 0,65 s | sem dano; some na cortina | Investida (frente) sai do círculo; esperar a saída pelo rastro de partículas |

- **Sinergia de onda:** Com Fumaça Tóxica é o combo de fumaça (zona que esconde o assassino) — onda tardia; sozinho, ensina leitura de rastro.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: deslizar em fumaça (andar).
- **Critérios de aceite:** Rastro de partículas sempre presente ao se mover; nunca golpe sem o faísca prévia das adagas. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

---

## Estágio 5 — Núcleo do Abismo

Cenários (fichas do autor): núcleo externo; trono ou abismo. Faixas de HP do estágio (mult 3,35, cálculo hits×HP §4.3): comum 91–152, rápido/à distância 76–107, suporte 183–243, elite 335–456.


### Sombra Primordial (`sombra_primordial`)

- **Traço do autor:** "Ser quase sem forma; muito perigoso". **Arquétipo (PROPOSTA):** fast elite (perigoso) · **Tier:** elite · **Estreia (PROPOSTA):** fase 121 (PROPOSTA).
- **Conceito:** A escuridão antes da forma: quase sem corpo, muito perigosa — o lacaio que o jogador respeita como mini-chefão, abertura do estágio final.
- **Leitura visual:** Massa de trevas absolutas com bordas em hachura viva e dois olhos antigos, forma que muda entre fera e figura alta sem nunca fechar; dano localizado: a massa perde densidade e os olhos apagam um a um (PROPOSTA visual).
- **Comportamento/IA:** Circula rápido, alterna rasante e golpe de garra de trevas e some por instantes entre ataques (cooldown); é o único lacaio comum do estágio com presença de elite — ondas com ela têm menos aliados. Conta 2 vagas de pressão.
- **HP/faixa:** 380 HP (~12,5 hits contados, tier elite do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Rasante primordial | Olhos acendem e a massa achata em linha, 0,60 s | 22 | Esquiva perfeita abre janela curta; Slot 1 (área) pega a passagem; não perseguir |
| Garra de trevas | Massa ergue um braço desproporcional, 0,70 s | 24 | Esquiva lateral e punir a recuperação; lançador (cima) interrompe o erguer |

- **Sinergia de onda:** Estreia sozinha ou com 1 aliado fraco; com Criatura do Vazio forma o par do incompreensível — só em ondas finais.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: mudar de forma ao deslizar (andar).
- **Critérios de aceite:** Some por instantes sempre com olhos/rastro denunciando o retorno; dano alto sempre telegrafado ≥0,60 s. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Corrupção Viva (`corrupcao_viva`)

- **Traço do autor:** "Matéria escura que se espalha". **Arquétipo (PROPOSTA):** controller (zona que cresce) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 123 (PROPOSTA).
- **Conceito:** Matéria escura que se espalha pelo chão e pelas paredes: a arena apodrece enquanto a luta dura, e matar rápido é a estratégia.
- **Leitura visual:** Massa pulsante de matéria negra com veias roxas escuras (sem confundir com a aura roxa da Morgana: é matéria, não aura) e bocas pequenas; a zona espalhada tem borda viva desenhada.
- **Comportamento/IA:** Fica quase imóvel e espalha zona de corrupção que cresce devagar a partir dela; dano por permanência na zona. Morrer para a expansão e a zona recua. Núcleo pulsante é o alvo.
- **HP/faixa:** 205 HP (~6,7 hits contados, tier suporte do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Espalhar corrupção | Veias acendem e a borda avança, 0,80 s por avanço | 9/s dentro da zona | Priorizar o núcleo (investida/Slot 3); lutar no chão limpo e não deixar a zona fechar a arena |
| Tentáculo de matéria | Bolha sobe na zona perto do jogador, 0,65 s | 16 | Sair da bolha marcada; esmagamento (baixo) no tentáculo o desfaz |

- **Sinergia de onda:** Com Alma Torturada/Espírito Caído atrás da zona vira cerco; com Criatura da Ruína, destruição + expansão só em onda final.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: pulsar e espalhar (andar = avançar a borda).
- **Critérios de aceite:** Zona tem teto de crescimento e recua ao morrer; sempre sobra chão limpo alcançável. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Guardião do Núcleo (`guardiao_do_nucleo`)

- **Traço do autor:** "Criatura gigante e resistente". **Arquétipo (PROPOSTA):** tank (elite) · **Tier:** elite · **Estreia (PROPOSTA):** fase 126 (PROPOSTA).
- **Conceito:** O gigante que guarda o núcleo: maior lacaio do jogo, parede final antes dos chefões — resistir a ele é o exame de tudo que os tanques anteriores ensinaram.
- **Leitura visual:** Colosso de pedra negra e matéria escura com núcleo luminoso no peito protegido por placas; dano localizado: placas caem e o núcleo exposto pulsa — mesma linguagem do Guardião da Lava, em escala final.
- **Comportamento/IA:** Avança muito devagar, ataca em área enorme com cooldown longo e protege o núcleo com os braços; janela é o núcleo exposto após o ataque pesado. Conta 2 vagas de pressão; ondas com ele são enxutas.
- **HP/faixa:** 440 HP (~14,4 hits contados, tier elite do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Pancada do núcleo | Braços erguem e o núcleo acende, sombra enorme, 0,90 s | 36 (pesado) | Esquiva para fora da sombra; núcleo exposto após a pancada = janela principal; esmagamento (baixo) nas placas |
| Onda de matéria | Núcleo pulsa e anel escuro se forma, 0,85 s | 18 + empurrão no anel | Pulo sobre o anel ou sair do raio; investida (frente) atravessa o anel no tempo certo |

- **Sinergia de onda:** Elite final; com Fragmento do Mal atrás dele, prioridade é o dilema. Prepara Besta Primordial (140) em porte, sem copiar a caçada.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: passos de colosso (andar).
- **Critérios de aceite:** Núcleo exposto sempre após o pesado; nunca dois Guardiões do Núcleo na mesma onda. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Espírito Caído (`espirito_caido`)

- **Traço do autor:** "Foi nobre; agora está corrompido". **Arquétipo (PROPOSTA):** melee (duelo aéreo curto) · **Tier:** comum · **Estreia (PROPOSTA):** fase 128 (PROPOSTA).
- **Conceito:** O nobre que caiu: espada, postura e asas partidas — duelo elegante e triste que antecipa o Anjo Caído sem roubar a cena dele.
- **Leitura visual:** Figura alta de vestes nobres rasgadas e asas negras partidas, espada fina e auréola apagada como coroa quebrada; dano localizado: penas caem e a veste rasga mais conforme apanha.
- **Comportamento/IA:** Flutua baixo, duela com cortes de espada e voo curto para reposicionar; invocado pelo Anjo Caído (ficha 130: ≤2 ativos, ≤4 total, fase B).
- **HP/faixa:** 128 HP (~4,2 hits contados, tier comum do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Corte nobre | Espada ergue em guarda alta, 0,55 s | 18 | Esquiva lateral e N-N-N; lançador (cima) acerta no voo curto |
| Mergulho partido | Asa partida abre e ele sobe um pouco, sombra marca, 0,65 s | 19 | Esquiva lateral; ele pousa desequilibrado = janela |

- **Sinergia de onda:** Invocação do Anjo Caído (130); com Alma Torturada forma o par dos caídos. Estreia antes da fase 130 nesta proposta para a invocação ser lida.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar baixo (andar).
- **Critérios de aceite:** Voo curto nunca o tira do alcance do lançador/Slot 3 por mais de instantes. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Criatura do Vazio (`criatura_do_vazio`)

- **Traço do autor:** "Vem de fora da realidade". **Arquétipo (PROPOSTA):** controller (realidade) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 132 (PROPOSTA).
- **Conceito:** O que vem de fora da realidade não obedece à arena: aparece onde não devia, dobra o espaço ao redor e some — estranheza com regras legíveis, não caos.
- **Leitura visual:** Forma impossível de membros em ângulos errados e buraco negro no peito, contorno que não fecha (traço quebrado de propósito); ao redor, o cenário distorce em arcos desenhados.
- **Comportamento/IA:** Teleporta curtas distâncias entre pontos marcados por distorção, ataca com membro estendido de ângulo impossível e recua para fora; entre aparições, a distorção denuncia o ponto de retorno.
- **HP/faixa:** 195 HP (~6,4 hits contados, tier suporte do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Membro impossível | Distorção abre ao lado do jogador e o membro sai dela, 0,65 s | 19 | Esquiva para longe da distorção; punir o membro estendido com N-N-N |
| Dobra de espaço | Arcos fecham num círculo no chão, 0,80 s | sem dano; troca a posição do jogador com a dela se estiver dentro (PROPOSTA — validar) | Sair do círculo antes de fechar; se trocar, investida (frente) recupera posição |

- **Sinergia de onda:** Com Sombra Primordial é o par final do incompreensível; com Fragmento do Mal, estranheza + suporte — ondas finais.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: aparecer por distorção (andar).
- **Critérios de aceite:** Toda aparição é precedida de distorção visível e som; troca de posição nunca joga em queda/zona sem saída. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Demônio Maior (`demonio_maior`)

- **Traço do autor:** "Muito mais forte que os demônios menores". **Arquétipo (PROPOSTA):** melee elite (duelo) · **Tier:** elite · **Estreia (PROPOSTA):** fase 134 (PROPOSTA).
- **Conceito:** O demônio maior é o Demônio Menor crescido em poder e malícia: duelo de garras e fogo com presença de comandante de onda.
- **Leitura visual:** Demônio alto e musculoso de chifres grandes e asas funcionais curtas, pele escura com veias de magma; dano localizado: asa rasga e chifre quebra conforme apanha, como no Demônio do Abismo em escala menor.
- **Comportamento/IA:** Duelista agressivo: garra dupla, salto com garra e sopro de fogo curto, com recuo e retorno medidos; comanda lacaios menores na onda (eles atacam após o gesto dele — IA de onda PROPOSTA). Conta 2 vagas de pressão.
- **HP/faixa:** 405 HP (~13,3 hits contados, tier elite do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Garra maior | Garras cruzam e o magma das veias acende, 0,60 s | 23 por garra | Esquiva entre garras; punir após a segunda; lançador (cima) no salto |
| Sopro de fogo | Peito enche e a garganta acende, 0,75 s | 20 em cone | Sair do cone lateralmente; investida (frente) atravessa por baixo do sopro se perto |

- **Sinergia de onda:** Com Demônios Menores/Espíritos Caídos é o comandante; nunca dois Demônios Maiores juntos. Prepara Drácula (150) em duelo, sem copiar formas.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: avanço com asas abertas (andar).
- **Critérios de aceite:** Comando de onda nunca faz todos atacarem juntos; teto de pressão vale mesmo com ele. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Fragmento do Mal (`fragmento_do_mal`)

- **Traço do autor:** "Pedaço do poder final". **Arquétipo (PROPOSTA):** support (amplificador) · **Tier:** suporte · **Estreia (PROPOSTA):** fase 137 (PROPOSTA).
- **Conceito:** Um pedaço do poder final flutuando: não bate forte, torna os outros piores — matar o fragmento primeiro é a lição, e ele sabe disso e foge.
- **Leitura visual:** Fragmento cristalino de matéria negra com núcleo de luz fria, girando devagar e soltando partículas que vão para os aliados; dano localizado: racha em estágios e o núcleo vaza luz.
- **Comportamento/IA:** Flutua atrás dos aliados amplificando dano/velocidade deles (valor PENDENTE) e foge do jogador; sozinho, dispara dardo fraco. Se não houver aliado, o amplificador não tem alvo e ele é só um alvo frágil.
- **HP/faixa:** 185 HP (~6,1 hits contados, tier suporte do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Amplificar | Partículas fluem dele para os aliados, 0,80 s | sem dano; aliados amplificados (valor PENDENTE) | Prioridade máxima: investida (frente)/Slot 3 nele antes dos amplificados; interromper o fluxo apanhando |
| Dardo do fragmento | Núcleo concentra luz, 0,60 s | 14 | Esquiva lateral; N-N-N resolve de perto |

- **Sinergia de onda:** Atrás de Guardião do Núcleo/Demônio Maior cria o dilema final de prioridade; nunca dois Fragmentos amplificando a mesma onda.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: girar flutuando e fugir (andar).
- **Critérios de aceite:** Amplificação tem teto e some ao morrer; nunca amplifica chefão (regra de justiça — invocação de chefão não recebe buff). Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Alma Torturada (`alma_torturada`)

- **Traço do autor:** "Espírito preso na escuridão eterna". **Arquétipo (PROPOSTA):** ranged (grito) · **Tier:** comum · **Estreia (PROPOSTA):** fase 142 (PROPOSTA).
- **Conceito:** A alma que grita: projéteis de dor e um grito que empurra — tristeza como arma, à distância, enquanto os outros fecham o cerco.
- **Leitura visual:** Espírito translúcido de figura acorrentada, boca aberta em grito permanente e correntes que arrastam no ar; dano localizado: correntes quebram uma a uma conforme apanha.
- **Comportamento/IA:** Flutua à distância média, dispara projéteis de dor em arco e grita em área quando o jogador aproxima; recua arrastando as correntes (som denuncia a posição).
- **HP/faixa:** 112 HP (~3,7 hits contados, tier comum do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Projétil de dor | Boca fecha e concentra um ponto de luz, 0,60 s | 16 em arco | Investida (frente) entre disparos; Slot 3 troca à distância |
| Grito de tormento | Correntes tensionam e o som sobe, 0,70 s | 14 + empurrão em raio curto | Esquiva para trás antes do estouro ou investida (frente) atravessando o raio no início |

- **Sinergia de onda:** Com Espírito Caído é o par dos caídos; com Corrupção Viva atrás da zona, cerco final.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: flutuar arrastando correntes (andar).
- **Critérios de aceite:** Grito sempre com subida de som + correntes tensionadas; empurrão nunca joga em zona sem telegrafia. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

### Criatura da Ruína (`criatura_da_ruina`)

- **Traço do autor:** "Ser que destrói tudo ao redor". **Arquétipo (PROPOSTA):** melee pesado (destruição de cenário) · **Tier:** comum · **Estreia (PROPOSTA):** fase 145 (PROPOSTA).
- **Conceito:** A ruína que anda: destrói pilares, chão e cobertura — a arena piora enquanto ela vive, e o jogador aprende a não depender do cenário.
- **Leitura visual:** Fera bruta de pedra negra e matéria escura com braços desproporcionais, sempre quebrando o que toca; dano localizado: placas e matéria caem, deixando rastro de detritos.
- **Comportamento/IA:** Avança destruindo elementos quebráveis do cenário (pilares/coberturas marcados) e ataca com pancadas em área; detritos viram zonas breves de perigo. Sem cenário quebrável, luta como melee pesado comum.
- **HP/faixa:** 148 HP (~4,9 hits contados, tier comum do Estágio 5) — proposta dentro da faixa; recalibrar só HP no playtest.

| Ataque | Telegrafia | Dano (proposta) | Resposta do jogador |
|---|---|---:|---|
| Pancada de ruína | Braço ergue e detritos caem dele, sombra marca, 0,80 s | 26 (pesado) | Esquiva para fora da sombra; janela com o braço preso nos detritos; esmagamento (baixo) no braço |
| Destruir cobertura | Vira para o pilar e o corpo inteiro recua, 0,85 s | 18 na zona do pilar + detritos | Não ficar atrás do pilar marcado; punir enquanto ela destrói (costas expostas) |

- **Sinergia de onda:** Com Corrupção Viva é destruição + expansão (onda final); com Guardião do Núcleo, dois pesos — só no fim do estágio. Relacionada na ficha da Besta Primordial (140) como lacaio do tema.
- **Animações (5 básicas):** idle; andar/deslocar; atacar (telegrafia + golpe); dano (localizado progressivo); morte — variação própria: arrastar os braços quebrando o chão (andar).
- **Critérios de aceite:** Só destrói elementos marcados como quebráveis; destruição nunca fecha rota obrigatória nem checkpoint. Telegrafias nos tempos da tabela, legíveis no mobile sem depender só de cor; vencível só com N-N-N/direcionais/esquiva, sem Slot/Ultimate e sem aura específica; números em dado editável.

---

## Pendências do autor (não inventadas nestas fichas)

1. **Fraquezas/resistências por aura** (vermelha/azul/roxa/verde/amarela):
   alguma, ou vale nenhuma aura obrigatória/premiada? Afeta as 36 fichas.
2. **Herói jogável por estágio/fase** (quando Roderick, Morgana, Calenor e
   Borin entram): as fichas assumem qualquer um dos cinco.
3. **Efeitos de suporte exatos:** Servo Amaldiçoado (cura x aceleração — o
   mesmo ponto aberto do Espírito da Árvore Morta), Fragmento do Mal
   (valor da amplificação) e Sussurro do Abismo (inversão de controles:
   entra ou é punição demais?).
4. **Efeitos de controle fortes:** Criatura do Vazio (troca de posição),
   Eco do Castelo (repetir golpe) e Ilusão Desfeita/Miragem Falsa
   (cópias sem dano) — o nível de engano está certo para o autor?
5. **Estreias e alocação fina por fase** (propostas acima, uma estreia a
   cada ~3 fases, evitando fases de chefão): em especial Miragem Falsa e
   Gárgula Viva/Espírito Caído estrearem antes dos chefões que os
   espelham/invocam (40/70/130) para a leitura ser ensinada antes.
6. **Nível de sangue/dano localizado em tela** (decisão já aberta) e
   aparelho mobile de referência para o critério de 60 fps com zonas,
   cópias e partículas de fumaça/areia.
7. **Slow-mo:** gatilhos/duração seguem a proposta do cálculo hits×HP
   (esquiva perfeita e quebra), aguardando a regra do autor.

## Antes de virar dado (checklist de implementação)

- [ ] Preencher `inimigos.csv` (36 linhas `pendente` → arquétipo, estreia,
      HP desta proposta, peso de pressão; velocidade/percepção/cooldown/
      telegrafia/aura de recompensa a fechar na implementação) e rodar o
      pipeline CSV→JSON + validador sem IDs antigos.
- [ ] Conferir contra a arte 4-por-imagem e as pastas de animação já
      criadas (45 pastas de lacaios, 5 movimentos cada) — silhueta aprovada
      manda na ficha, não o contrário.
- [ ] Playtest por estágio medindo tempo por lacaio e hits (faixas do
      cálculo); ajustar só HP na primeira iteração.

