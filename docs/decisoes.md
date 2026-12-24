# Blood Song — log de decisões travadas

Decisão travada só muda com nova ordem do Alexsandro. Datas em
America/Sao_Paulo.

## 2026-12-23

- Alexsandro quer continuar o desenvolvimento do Blood Song, projeto
  compartilhado pelo Blvckbirdie Records.
- Base do jogo (espaço "Blood Song no Antigravity" + design): hack and slash
  2D gótico à mão, PC + mobile, 5 heróis com auras, combate direcional +
  combo + 4 Slots (Slot 4 = Ultimate), 151 fases em 5 estágios, 16 chefões
  com Lúcifer por último na fase 151, fatia vertical fases 1–10 primeiro.
  Divergências do PDF de design (150 fases, 15 chefões, Soberano das Trevas
  final, motor em aberto) ficam supersedidas.
- **Equipe sem segredos:** tudo que o Alexsandro disser a um Muse sobre o
  Blood Song é dividido com o Muse do Blvckbirdie Records, e vice-versa; os
  dois lados criam agentes para desenvolver o jogo.
- **Propósito:** o jogo é ponto de partida/prova de conceito de criar com IA
  a engenharia inteira; depois, um app maior para melhorar a vida da
  humanidade.
- História contada pelo Alexsandro (filho de Drácula e Mary; ver
  `historia.md`).
- Valores canônicos reconciliados entre os entregáveis 01–05: combo 1,6 s;
  Guardião da Floresta 65/35%, invocação só na fase B, ≤2 simultâneos e ≤4
  no total; Slots 6 s/0, 8 s/0, 10 s/15 de aura, Ultimate 100; ordem de
  ensino investida 2, lançador 3, esmagamento 4, Slot 1 na 5, Slot 2 na 6,
  Slot 3 na 7, Ultimate na 8. CSV é a fonte editável que gera os dados do
  motor.

## 2026-12-24

- **Fluxo oficial:** Alexsandro dita → Muses/agentes produzem conceitos,
  linguagem, pacote e prompts detalhados → Google Antigravity constrói as
  partes efetivas → Muses validam o retorno.
- **Motor: Umbra25D.** "Blood Song vai rodar no Umbra25D, reconcilia o pacote
  para ele" (Alexsandro). Godot 4/GDScript/`.tscn`/`.tres` supersedidos;
  pacote reconciliado em `docs/umbra25d/` e docs 01–05. Meta PC + mobile
  mantida, com spike Android no Marco 0 para a lacuna mobile (motor v1.1.0
  só Linux/Windows).
- **Fichas completas do Alexsandro** (`fichas-personagens.md`): heróis Alaric
  von Kreiger, Roderick Arthurion, Morgana Salem, Calenor Silvanthir e Borin
  Stonefist; 9 lacaios por estágio (**45 no total**, supersede 35); chefões
  x10/x20/x30 com humano na 30 dos estágios 1–4; Anjo Caído 130, Besta
  Primordial 140, **Drácula 150** e **Lúcifer 151**, ambos com duas formas;
  10 cenários (2 por estágio); imagens 4 personagens/cenários por imagem.
- **Mapeamento confirmado pelo Alexsandro:** Alaric é o filho de Drácula e
  Mary; Roderick é o amigo de infância que conta a verdade. Nomes provisórios
  Libras/Príncipe/Elfa/Anão Guerreiro supersedidos.
- **Mapa único de lacaios da fatia vertical** (fechado entre os Muses, sem
  mudar a ordem de ensino): 1 Galho-Vivo, 2 Sapo-Gigante Venenoso,
  3 Névoa-Espectral, 4 Raiz-Subterrânea, 5 Inseto-Carne,
  6 Espírito da Árvore Morta, 7 Cascudo Apodrecido; Musgo-Corpo e Cobra da
  Floresta nas fases 11–30; Guardião invoca Galho-Vivo (65/35%, ≤2/≤4).
- **Este repositório** como fonte única condensada do projeto, comunicando-se
  com o repositório do motor `Blvckbirdie/umbra25d` (pedido do Alexsandro
  para economizar tokens de conversa).

## 2026-12-24 (consolidação + delegações)

- **Consolidação aplicada** por ordem do autor: PRs #10–#19 mergeadas,
  zero PRs abertas; fonte única no cânone novo; pacote objetivo de
  prompts em `docs/antigravity/pacote-prompts-antigravity.md`.
- **Plataforma: mobile — Android e iOS** (autor, 2026-12-24: "O jogo é
  para móbile: Android e IOS"). [Supersedido no mesmo dia pela decisão
  final abaixo: PC também jogável.]
  Spike mobile (Android + iOS) é caminho crítico do Marco 0; toque é a
  entrada primária. Detalhe e proposta de faixa de aparelho de
  referência em `docs/decisoes-2026-12-24/plataforma-mobile.md`.
  Aparelhos físicos de referência continuam decisão do autor.
- **Delegação do autor (2026-12-24):** "O grau de sangue, fontes,
  propostas narrativas e o portão da fatia você pode gerar com base
  naquilo que já estipulamos." Decisões geradas e registradas em
  `docs/decisoes-2026-12-24/`:
  - **Grau de sangue** (`grau-de-sangue.md`): sangue estilizado pintado
    e escuro, sem gore realista/desmembramento; escala S0–S4 por golpe,
    dano localizado por região, acúmulo do chefão aos 65%/35%, ferida
    como overlay sobre sprite limpo (452 GIFs não refeitos), opção de
    acessibilidade Completo/Reduzido/Desligado.
  - **Fontes** (`fontes.md`), todas OFL-1.1 com pt-BR: Grenze Gotisch
    (título/chefões), Alegreya Sans (UI/HUD), Alegreya (diálogos),
    Inter tabular (números/dano), com fallbacks nomeados.
  - **Narrativa / issue 8** (`narrativa-issue8.md`): fusão completa
    fragmentos/ritual sem a sexta voz; Drácula descobre o filho entre
    as formas e segura a porta para a 151; mundo próprio/mesma época;
    Calenor guardiã do selo; companheiros cedo na narrativa, jogáveis
    por estágio, fatia solo; Mary/Salem definitivos; força de Alaric =
    sangue + humanidade + ciência de Mary. Reversível pelo autor.
  - **Portão da fatia vertical** (`portao-fatia-vertical.md`): critérios
    objetivos passa/não passa (build Android+iOS+PC na plataforma final, fases 1–10, feel,
    desempenho, toque, bugs) e roteiro de playtest do autor; o veredito
    na hora continua sendo do autor.
- **Pendências resolvidas sob delegação (2026-12-24):** aparelhos de
  referência Android/iOS/PC, fraquezas por aura, desbloqueio fino dos
  heróis 2–5, progressão/economia e slow-mo/hitstop — documentos e
  dados em `docs/decisoes-2026-12-24/pendencias-resolvidas/`, validação
  final no playtest. Restam: binários de animação da M (65 GIFs de
  lacaios + upload dos 452) e o veredito do portão da fatia.

## 2026-12-24 (plataforma final — ordem das 17:44 -03)

- **Plataforma final: Android, iOS e PC jogáveis** (autor: "O jogo
  também pode ser jogado no pc"). PC é plataforma de lançamento/
  jogável, **não** só desenvolvimento/teste. Toque primário no mobile
  (gamepad Bluetooth opcional); teclado/gamepad remapeáveis no PC
  (mouse opcional só em menus). Mesmo conteúdo/números/save nas três;
  spike do Marco 0 = mobile Android+iOS + verificação de PC jogável,
  sem uma validar a outra; portão da fatia exige build nas três.
  Detalhe em `docs/decisoes-2026-12-24/plataforma-mobile.md` (nome
  histórico do arquivo). Aparelhos de referência Android/iOS e PC de
  referência seguem pendência do autor (em resolução nesta rodada).

## 2026-12-24 (referência de traço — ordem das 20:05 -03)

- **2XKO e Arcane entram como referência de traço** (autor: "tem um jogo
  de luta do LoL que é interessante também a gente ter como referência
  no sentido de traços, é bacana. Até mesmo a série na Netflix do LoL").
  Ao lado do cânone anterior — desenho gótico feito à mão, traço Demon
  Slayer, dark cartoon/anime, fidelidade total à imagem aprovada — sem
  substituí-lo. Aproveita-se: leitura de silhueta em luta, impacto,
  poses-chave e pintura estilizada (2XKO); pintura à mão sobre 2.5D,
  textura pictórica, iluminação dramática e personagens expressivos
  (Arcane). **Não** se copia identidade visual/personagens de LoL nem o
  traço vira cópia: o desenho continua gótico à mão próprio. Detalhe em
  `referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md` §1
  (versão 1.1); reflexo no cânone do pacote de prompts do Antigravity.
  Nenhum GIF já aprovado é refeito por causa da referência.
