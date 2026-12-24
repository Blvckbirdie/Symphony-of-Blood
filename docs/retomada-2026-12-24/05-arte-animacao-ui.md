# Blood Song — Retomada 05: Arte / Animação / UI

**Data:** 2026-12-24 · **Frente:** arte, animação e UI/HUD/touch
**Fontes verificadas (leitura apenas, clones/GitHub intactos):**
`repos/symphony/referencias-design/`, `agentes-design/`, `animacao-lab/`,
`docs/04-arte-animacao-ui.md`, `docs/movimentacoes-gifs.md`,
`docs/umbra25d/04-lacuna-mobile.md`, `prompts/05-hud-fatia-vertical.md` e os
locais `criterios-revisao-gifs.md` + `analise-cenarios.md` (shared da M).

**Cânone aplicado:** desenho gótico feito à mão, traço Demon Slayer/dark
cartoon (tinta forte, auras elementais em fitas), fidelidade total à imagem
aprovada, dano localizado, gravidade Castlevania, combos de 200–300 hits sem
repetir movimentos, 76 sujeitos em 21 imagens (4 por imagem), sprites do
Copilot rejeitados (issue 9), ficha técnica estética do autor pendente
(issue 2).

---

## (a) Estado real das pastas de arte (contagens verificadas no clone)

| Pasta | Arquivos | Conteúdo real |
|---|---:|---|
| `referencias-design/` | **8** (todos `.md`) | README geral + READMEs de `personagens/`, `cenarios/`, `animacao/`, `ui/`, `ficha-tecnica/` + `MODELO-FICHA-TECNICA.md` + `animacao/movimentos/MANIFESTO.md` |
| `agentes-design/` | **6** (todos `.md`) | README + 5 fichas de agente (concept, animação, cenários, UI/HUD, revisor de consistência) |
| `animacao-lab/` | **5** | `README.md`, `animacao_lab.py` (211 linhas), `dados/matriz_golpes.json` (454 linhas), `dados/movimento.json`, `testes/test_animacao_lab.py` (110 linhas) |
| **Imagens no clone inteiro** | **0** | Nenhum `.gif`, `.png`, `.jpg` ou `.webp` em todo o repositório clonado |

### Divergência crítica: o texto descreve binários que não estão no repo

Os READMEs registram produção que **não existe no clone** (bloqueio conhecido:
as ferramentas GitHub disponíveis só aceitam texto UTF-8; binário só sobe pela
web ou `git push` do dono):

- `personagens/README.md`: afirma `transparentes/` com **69 PNGs** individuais
  (5 heróis, 16 chefões, 45 lacaios, formas monstruosas de Drácula/Lúcifer e
  variante do Alaric com espada maior). A pasta **não existe** no clone.
  Recortes problemáticos registrados: `fumaca-toxica`, `lucifer-demonio`,
  `diabrete-de-lava`, `demonio-maior` (pouca transparência) e resíduos claros
  de aura no Alaric.
- `referencias-design/README.md` (estado da noite de 2026-12-24): afirma
  `cenarios/cenarios-estagios-1-2.webp` (floresta densa, pântano, deserto de
  miragem, ruínas) e `ui/` com `tela-inicial.webp`, `tela-carregamento.webp`,
  `configuracao-golpes.webp`. **Nenhum existe** no clone.
- Ao mesmo tempo, os READMEs de `personagens/`, `cenarios/`, `animacao/` e
  `ui/` dizem "Referências aprovadas: (nenhuma ainda — aguardando a ficha
  técnica estética)". Ou seja: mesmo onde houve geração, **nada está registrado
  como cânone aprovado** nas subpastas.
- `animacao/movimentos/MANIFESTO.md` é o **único** arquivo da pasta de
  movimentos. E está **desatualizado** em relação ao retrato da M: o manifesto
  do repo registra principais **13/180+**, chefões **0/~112**, lacaios
  **0/225**; o retrato da manhã (via `criterios-revisao-gifs.md`) é **440
  GIFs** — principais 180/180, chefões 112/112, lacaios 148/225. Os binários
  estão no pacote local da M, **não no repositório**, e a M está no limite de
  uso com o pacote pausado. O próprio critério de revisão diz que "o manifesto
  atualizado é a fonte oficial da contagem" — hoje o manifesto do repo **não**
  cumpre esse papel.

### O que está sólido (texto/especificação)

- **Agentes de design (5 fichas):** missão, entradas, entregáveis e aceite por
  papel; regra de ouro repetida em todas: campo vazio na ficha técnica =
  perguntar ao autor, nunca inventar; nada vira cânone sem aprovação dele.
- **Animação Lab:** especificação executável em papel — matriz de golpes
  (5 heróis × 14 contextos = 70 golpes singulares com assinatura de
  trajetória), modelo de dano localizado (força/ângulo/ponto de impacto →
  região, ferida, sangramento, hitstop, knockback), simulador de combo longo
  sobre a janela travada de 1,6 s (decay + anti-spam como **propostas**) e
  `movimento.json` com a base Castlevania do Umbra25D (120 Hz, gravidade
  −36/−52 m/s² assimétrica, jump cut 0,45, apex hang 0,75, coyote 83 ms,
  buffer 100 ms, hitstop 100 ms) + variação por personagem como proposta.
  Status declarado: **proposta inicial aguardando aprovação** — nomes de
  golpes e variações não são cânone.
- **Folha de movimentos:** 20+ movimentos por principal (idle/conversação,
  andar, correr, pular, double jump, cair, dash, dash aéreo, esquiva, N-N-N,
  cima, frente, baixo, pós-dash, pós-esquiva, aéreo, Slots 1–4/Ultimate,
  dano, morte, respawn, entrada, vitória), folha de 12 quadros, proporção
  travada, micromovimentos; GIF = prévia de timing, folha transparente = fonte
  para o motor. Hierarquia travada: 9 principais (5 heróis + Drácula e
  Lúcifer nas duas formas) × 20 = 180; 14 chefões × ~8 = ~112; 45 lacaios × 5
  = 225. **Total da folha: 517 GIFs**; pelo retrato da M faltam **77 de
  lacaios** (225 − 148), presumivelmente Estágios 4 e 5.
- **Traço aprovado registrado:** Demon Slayer; Alaric e Lúcifer de cabelo
  branco (Lúcifer homem), Morgana sem chapéu, espada do Alaric maior crescendo
  até +30%.

**Resumo do estado:** a frente de arte é hoje **100% especificação e 0% asset
no repositório**. Todo binário produzido (69 PNGs, 1 folha de cenários, 3 telas
de UI, 440 GIFs) vive fora do repo, em pacote local — risco de perda e de
divergência entre o que o texto afirma e o que existe.

---

## (b) Ficha técnica estética — estrutura pronta para o autor preencher (issue 2)

Base: `referencias-design/ficha-tecnica/MODELO-FICHA-TECNICA.md` (9 seções).
Abaixo, a estrutura consolidada para preenchimento — o autor dita, os agentes
preenchem. **Nenhum campo de conceito foi inventado**: onde já há decisão
travada, ela aparece marcada **[travado]** para o autor só confirmar; o resto
é pergunta aberta. Campo vazio = agente não inventa.

### 0. Identificação e autoridade
- Versão da ficha / data / o que substitui: ______
- Imagem-mãe aprovada que trava o estilo (arquivo): ______
- Regra de precedência: esta ficha vence o guia `docs/04-arte-animacao-ui.md`
  onde divergir **[travado no README da pasta]**

### 1. Conceito estético
- Em uma frase, o jogo parece o quê? ______
- Referências principais (anime, desenho, jogo, ilustrador) e **o que copiar
  de cada uma**: ______  · Traço Demon Slayer/dark cartoon **[travado]**
- O que o visual transmite (terror, melancolia, ação, beleza — em que ordem):
  ______

### 2. Traço
- Linha: espessura, variação, limpa/suja, tinta forte **[travado]**; detalhe: ______
- Sombreamento: cel shading / hachura / gradiente / misto: ______
- Nível de detalhe em tela por categoria (principal × lacaio × chefão): ______
- Rastro de golpe pintado na cor da aura, mancha de pincel (não neon)
  **[registrado no doc 04 — confirmar]**

### 3. Paleta
- Cores dominantes do jogo e de cada estágio (1 floresta/pântano, 2
  miragem/deserto, 3 castelo, 4 submundo, 5 núcleo): ______
- Auras **[travado]**: Alaric vermelha, Roderick azul, Morgana roxa densa,
  Calenor verde, Borin amarela — tonalidade exata (amostra/hex) de cada: ______
- Régua das trevas: como a paleta muda da fase x1 à x30 de cada estágio: ______
- Cores proibidas / reservadas (ex.: inimigo comum nunca usa as 5 cores puras
  das auras **[doc 04 — confirmar]**): ______

### 4. Proporções e silhueta
- Proporção dos heróis (cabeças de altura, realista × estilizado): ______
- Silhueta e leitura de cada herói em movimento: ______
- Escala de lacaios e chefões em relação ao herói: ______
- Física por estatura **[travado no manifesto]**: Alaric equilibrado,
  Roderick avança, Morgana flutua/recua, Calenor leve, Borin pesado/lento,
  Drácula/Lúcifer humanos elegantes e formas monstro/demônio maciças

### 5. Animação
- Estilo de movimento (fluido × limitado estilo anime × exagerado): ______
- FPS alvo; folha de 12 quadros com micromovimentos **[travado]**; keyframe ×
  interpolação: ______
- Princípios obrigatórios (antecipação, squash and stretch, hitstop, rastro):
  ______ · Dano localizado e gravidade Castlevania **[travado]**
- **Grau de sangue/ferida em tela** (decisão explicitamente do autor no
  Animação Lab): ______
- Como cada herói se move diferente (peso, velocidade, postura): ______

### 6. Cenários
- Traço e paleta dos 10 cenários; camadas de parallax: ______
- Contraste cenário × personagem (leitura em combate): ______

### 7. UI/HUD
- Estilo de HUD, menus e diálogos (gótico desenhado × limpo × misto): ______
- Tipografia de referência (títulos góticos × leitura): ______
- Cor de destaque = aura do herói selecionado **[doc 04 — confirmar]**

### 8. Referências aprovadas
- Imagens/links aprovados e o que é cânone em cada um (traço, cor, proporção):
  ______
- Onde ficam: `personagens/`, `cenarios/`, `animacao/`, `ui/`

### 9. O que evitar
- Estilos, cores, proporções ou movimentos proibidos: ______
- Erros já rejeitados que não podem voltar: sprites procedurais do Copilot
  **[travado, issue 9]**; outros: ______

### 10. Especificações técnicas de produção *(campos novos propostos — sem eles
a revisão de GIFs não tem contra o que conferir)*
- Canvas, âncora/ponto de chão e resolução por categoria: ______
- Cadência (fps) do GIF de prévia e formato da folha transparente-fonte: ______
- Nomenclatura: português sem acento, sujeito primeiro
  (`alaric-concept-v1.png`) **[travado no README]**; rejeitada marcada
  `rejeitada-` com motivo **[travado]**
- Quem aprova cada categoria e onde a aprovação é registrada (linha no README
  da subpasta) **[travado]**

---

## (c) Plano de arte 4-por-imagem e de refazer sprites (issue 9), sem depender dos binários da M

Premissa: **não contar com os 440 GIFs nem com os 69 PNGs** enquanto não
estiverem no repositório. O plano abaixo produz tudo a partir de texto que já
está no repo (fichas, manifesto, matriz de golpes, critérios de revisão) e
trata o pacote da M, se um dia subir, como **aceleração** (conferir e
aproveitar o que passar na revisão), nunca como dependência. Sprites do
Copilot: **não usar como referência, substituição ou conserto** — refazer do
zero a partir da imagem aprovada.

### C.1 Concepts 4-por-imagem — 76 sujeitos em 21 imagens

Conta travada: 5 heróis + 45 lacaios + 16 chefões + 10 cenários = 76 sujeitos.

| Bloco | Sujeitos | Imagens | Agrupamento |
|---|---:|---:|---|
| Heróis | 5 | 2 | 4 + 1 (segunda folha completa com variante/turnaround do 5º, ex.: Alaric espada +30%) |
| Lacaios + chefões, estágios 1–4 | 12/estágio (9+3) | 3/estágio = 12 | grade 2×2 por imagem |
| Estágio 5 (formas duplas Drácula/Lúcifer) | 13 | 4 | inclui as 4 formas como sujeitos próprios |
| Cenários | 10 | 3 | 4 + 4 + 2 (+2 variações de trevas/arena final na 3ª folha) |
| **Total** | **76** | **21** | |

Ordem de produção (cada folha só avança com aprovação do autor registrada no
README da subpasta):

1. **Trava de estilo primeiro:** 1 folha-piloto (heróis) aprovada contra a
   ficha técnica (issue 2). Sem ficha preenchida, gerar só o piloto — não
   escalar geração sobre conceito não travado.
2. **Fatia vertical:** Estágio 1 completo (3 folhas de sujeitos + cenários 1A/1B
   na folha de cenários 1) — é o que alimenta as fases 1–10.
3. **Estágios 2–5** na ordem, reaproveitando o prompt-molde aprovado (uma
   variável por vez: sujeito novo, mesmo traço/paleta/grade).
4. **Recorte:** cada sujeito vira PNG transparente individual (o substituto
   verificável dos "69 PNGs"), com os 4 recortes problemáticos conhecidos
   (Fumaça-Tóxica, Lúcifer demônio, Diabrete de Lava, Demônio Maior) revisados
   individualmente, nunca por amostragem.
5. **Registro:** linha no README da subpasta por imagem aprovada (o que é
   cânone nela); rejeitada sai ou entra marcada `rejeitada-` com motivo.
6. **Upload de binários:** fechar o gargalo na origem — o dono sobe pela web
   do GitHub ou `git push` local ao fim de cada bloco aprovado, para o repo
   voltar a ser a fonte única. Enquanto isso não acontece, **nenhum relatório
   deve afirmar binário "no repo"**.

### C.2 Refazer sprites/animações (issue 9) sem os binários da M

Unidade de produção = **1 GIF por movimento**, casado ao controle, a partir da
imagem aprovada do personagem (fidelidade total, sem redesenho livre). Folha
de 12 quadros, proporção travada, micromovimentos; folha transparente é a
fonte para o Umbra25D, GIF é prévia de timing.

| Categoria | Folha | Total | Prioridade |
|---|---|---:|---|
| 9 principais (5 heróis + Drácula/Lúcifer ×2 formas) | 20+ movimentos | 180 | 1 — começando pelo Alaric (referência de quantidade e da fatia vertical) |
| 14 chefões | ~8 (idle, andar, assinaturas, telegrafia, stagger, dano, morte, entrada) | ~112 | 2 — Guardião da Floresta primeiro (fase 10) |
| 45 lacaios | 5 básicos (idle, andar, atacar, dano, morte) | 225 | 3 — 9 do Estágio 1 primeiro; Estágios 4–5 são os 77 que faltavam no retrato da M |
| **Total** | | **517** | |

Pipeline por lote (repetível por qualquer frente — esta conta, Antigravity ou
a M quando voltar — porque tudo que ele consome é texto do repo):

1. **Contrato antes da geração:** atualizar o `MANIFESTO.md` para a contagem e
   a lista reais (nome de arquivo, personagem, movimento, controle, canvas,
   âncora, cadência). Manifesto é o contrato; arquivo fora do manifesto não
   entra, e manifesto não se altera para o arquivo errado parecer certo.
2. **Prompt-molde por categoria** derivado da ficha técnica + imagem aprovada +
   movimento singular da matriz de golpes (assinatura única — o validador do
   Animação Lab reprova nome/assinatura repetidos; combos de 200–300 hits sem
   repetir movimento dependem disso).
3. **Geração em lotes pequenos** (1 personagem por lote; principais um a um),
   nunca a folha inteira de uma vez sem revisão intermediária.
4. **Revisão censitária** pelos critérios da seção (d); quem conserta não
   aprova o próprio conserto.
5. **Aceite por categoria** (seção d) e só então upload dos binários pelo dono
   + manifesto marcado como conferido arquivo a arquivo.
6. Se o pacote da M subir um dia: rodar a **mesma** revisão censitária sobre
   os 440 e reaproveitar só o que passar; o restante entra na fila de refazer
   acima. Nada é aceito "porque já foi feito".

Risco declarado: refazer 517 GIFs do zero é o caminho longo; ele só é o plano
porque os binários atuais não estão acessíveis/verificáveis. A decisão de
esperar a M ou refazer é do autor — o plano acima mantém a fatia vertical
(Alaric + Estágio 1) destravada nos dois cenários.

---

## (d) Critérios de revisão de GIFs (resumo) e análise dos 10 cenários

### D.1 Revisão de GIFs — resumo de `criterios-revisao-gifs.md`

- **Unidade:** 1 GIF, conferido em 4 níveis — frame a frame; movimento
  completo; folha do personagem; contexto de combate (controle, encadeamento,
  dano localizado, gravidade, combo). Frame bonito isolado não aprova.
- **Checklist (10 frentes):** identidade/fidelidade à referência; pose e ação
  legíveis sem o nome do arquivo; continuidade (sem saltos, loop fechado);
  timing (antecipação/ativo/recuperação, frame ativo identificável); chão e
  gravidade Castlevania (sem deslize/flutuação/penetração); arma/aura/efeitos
  contínuos sem esconder o personagem; **dano localizado** na região atingida;
  correspondência GIF × controle do manifesto; fundo/transparência limpos
  (teste sobre claro, escuro e quadriculado); técnica (nome, canvas, âncora,
  resolução, cadência conferem com o manifesto).
- **Severidades:** *Bloqueante* reprova (irreconhecível, redesenho livre,
  movimento errado, duplicação, quebra de continuidade, dano em região errada,
  fundo residual extenso, sprite do Copilot). *Maior* corrige antes do aceite
  da categoria. *Menor* vai ao backlog só sem acúmulo — repetição vira defeito
  sistêmico. **Nada de "aprovado com ressalva" com bloqueante ou maior aberto.**
- **Códigos:** ID, COR, PRO, POS, CON, LOO, TIM, GRA, ARM, DAN, CTL, SIN, FUN,
  TEC — relatório por GIF com frames afetados, evidência e correção esperada
  (retorno à referência aprovada, nunca design novo).
- **Cobertura:** revisão censitária 100%; segunda revisão independente —
  principais 100%, chefões 30% de cada um, lacaios 20% de cada estágio,
  recortes prioritários e corrigidos 100%. Expande para 100% da categoria se
  houver bloqueante na amostra, mesmo código em 3+ GIFs, duplicação ou
  reprovação > 5%.
- **Conserto:** agentes podem sozinhos remover fundo/franja, alinhar
  canvas/âncora/escala, restaurar cor/proporção da referência, fechar loop,
  corrigir chão e nomenclatura. **Escalam antes:** mudança de design/paleta/
  proporção, movimento novo, timing que afete impacto/cancelamento, remover
  aura/arma, aceitar duplicação, regenerar folha inteira. Nova versão
  identificável, sem sobrescrever a anterior; revalidação integral.
- **Estação de teste:** fluidez tipo Shadow Hunter, gravidade tipo Castlevania
  SotN — resposta ao controle, cancelamentos sem corte, combo de 200–300 hits
  sem repetir movimento com registro auditável de IDs, frame ativo = contato,
  dano localizado legível em combo rápido.
- **Aceite por categoria:** principais com folha completa e zero
  bloqueante/maior; chefões legíveis em escala de combate; lacaios com
  silhueta reconhecível em gameplay e pendências dos Estágios 4–5
  explicitamente abertas. Aceite geral só com manifesto e arquivos conferindo.

### D.2 Os 10 cenários — o que está pronto e o que falta

**Pronto (proposta completa em `analise-cenarios.md`, aguardando validação):**

- Princípio estrutura estática × textura viva (névoa, brasas, água etc. em
  ciclos lentos de 4–8 s; GIF prova o ambiente vivo sem deformar o jogável).
- Regras gerais: plano jogável mais legível, fundo mais escuro/dessaturado que
  personagens, decoração que não imita inimigo/plataforma/item, parallax em 6
  camadas, régua de trevas por trecho de fases (1–10 legível → 21–29 trevas
  dominantes → fase 30 dramática mas legível → 151 tratamento único).
- Matriz proposta dos 10: 1A Floresta dos Galhos Mortos / 1B Pântano da Névoa
  Baixa; 2A Dunas dos Ossos / 2B Necrópole do Sultão; 3A Muralhas e Pátio /
  3B Salões Internos do Castelo; 4A Margem do Rio de Cinzas / 4B Forjas e
  Cavernas; 5A Planície Primordial / 5B Catedral do Trono do Abismo — cada um
  com identidade, paleta proposta, luz, textura viva e riscos próprios.
- Geração em 3 folhas de 4 (1A–2B; 3A–4B; 5A–5B + 2 variações), prompt-base
  único (side-scrolling 2D, gótico dark cartoon à mão, sem personagens/texto/
  UI), checklist de aceite do GIF de cenário e ordem de produção.

**Falta / divergências:**

1. **Nada aprovado:** nomes, paletas e composições são proposta de agente, não
   decisão do autor; o README de `cenarios/` registra "(nenhuma ainda)".
   Divergência de nomenclatura a reconciliar: a folha citada no README geral
   fala em "floresta densa, pântano, deserto de miragem e ruínas" — nomes
   diferentes dos propostos na análise.
2. **Binário ausente:** a folha `cenarios-estagios-1-2.webp` citada não está no
   clone; cenários 3A–5B nem como citação existem.
3. **Validação com a ficha técnica (issue 2)** antes de gerar em escala — a
   própria análise condiciona os prompts a isso.
4. **Estrutura estática aprovada antes do GIF** com textura viva, por cenário;
   depois GIF-piloto por estágio (começando pelo 1), teste com personagens
   claros/escuros, HUD e escala mobile.
5. **Variações de trevas** por cenário (as 151 fases repetem 10 bases) e
   composições únicas de arena de chefão — só descritas como régua, não
   produzidas.
6. **Manifesto de cenários** (estágio/cenário/variação por arquivo) — não
   existe; hoje só há manifesto de movimentos.

---

## (e) UI/HUD/touch — estado e lacunas

### Estado

- **Especificação de design completa** no `docs/04-arte-animacao-ui.md` §4:
  HUD de combate (retrato, vida vermelho-sangue, aura na cor do herói, combo à
  direita com marcos 10/25/50, Slots 1–4 com véu de recarga, barra de chefão
  inferior central com marcas de fase, poções), preparação de slots (arrastar
  no mobile, selecionar/confirmar no PC, prévia animada), menus (principal em
  pergaminho, pausa, opções com tamanho de botões de toque/remapeamento/
  redução de flashes, morte, vitória), base 1920×1080 responsiva, áreas
  seguras de 48 px, texto mínimo de 20 px, paisagem obrigatória no mobile.
- **Touch especificado** (§4.3): direcional virtual à esquerda; ataque grande,
  pulo, esquiva e Slots 1–4 em arco à direita (os ícones **são** os botões);
  mínimo 64×64 px em 1080p com área de toque maior que o desenho; tamanho/
  opacidade/espelhado para canhotos configuráveis; botões só aparecem com
  toque.
- **Prompt de implementação pronto:** `prompts/05-hud-fatia-vertical.md` — HUD
  da fatia vertical sobre o `HudRenderer`/`vk_hud` do Umbra25D, com estados
  (aura cheia pulsando no Slot 4, recarga/pronto/sem aura, combo expirando,
  vida baixa), barra do Guardião com marcas 65%/35% e checks de lógica.
  Placeholder legível basta; arte final é outra frente.
- **Agente dono definido:** `agentes-design/04-agente-ui-hud.md`.

### Lacunas

1. **Arte de UI ausente do repo:** as 3 telas citadas (`tela-inicial`,
   `tela-carregamento`, `configuracao-golpes`) não estão no clone; README de
   `ui/` registra nenhuma referência aprovada. Faltam ainda, pela própria
   citação: **menu de compra/loja, mapas/seleção de fases, construção de runas
   e tela de controles**.
2. **Texto/fonte do motor não documentados:** o prompt 05 manda confirmar no
   código se o `HudRenderer` desenha texto; se não houver, reportar o gap —
   número de HUD não pode virar imagem fixa. Sistema de
   texto/menus/diálogos/localização idem (pendência registrada no README de
   `ui/`): formato de UI não fecha antes do prompt 00 do Antigravity.
3. **Touch não existe no motor:** Umbra25D v1.1.0 é Linux/Windows com
   teclado/gamepad/mouse (GLFW3); multitouch, plataforma mobile, render e
   áudio mobile são camada inteira a construir (spike Android no Marco 0,
   `docs/umbra25d/04-lacuna-mobile.md`). O prompt 05 é explicitamente **sem
   botões de toque** (regra global 8) — touch é frente posterior, e qualquer
   promessa de mobile antes de um build rodando no aparelho é hipótese.
4. **Dependência da ficha técnica (issue 2):** estilo de HUD/menus e
   tipografia são campos dela; sem preenchimento, UI final não trava — só
   placeholder e especificação.
5. **Divergências menores a reconciliar:** marcos de combo (doc 04: 10/25/50;
   prompt 05: 10/25/50/100) e posição única do contador de combo (o prompt 05
   já exige declarar uma só fonte). Nomenclatura antiga "Libras" ainda aparece
   no prompt 05 no lugar de Alaric.

---

## Conclusões para a retomada (ordem sugerida)

1. **Autor preenche a ficha técnica (issue 2)** — destrava traço, paleta,
   tipografia e grau de sangue; sem ela, toda geração nova é piloto.
2. **Fechar o gargalo de binários:** upload pelo dono (web/`git push`) do que
   já existe no pacote local, ou decisão explícita de refazer pela seção (c).
   Atualizar o `MANIFESTO.md` para refletir a contagem real (440 no retrato da
   M × 13 no repo hoje).
3. **Fatia vertical de arte:** folha-piloto de heróis → Estágio 1 (sujeitos,
   cenários 1A/1B, folha completa do Alaric, HUD placeholder do prompt 05).
4. **Revisão censitária** de tudo que entrar, pelos critérios da seção (d) —
   inclusive do pacote da M, se subir; sprites do Copilot fora, sempre.
5. **UI:** produzir as 4 telas faltantes (loja, mapa/seleção, runas, controles)
   só depois da ficha; touch aguarda o spike mobile do motor.
