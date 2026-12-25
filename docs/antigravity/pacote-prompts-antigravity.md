# Blood Song — Pacote objetivo de prompts para o Antigravity

> **Data:** 2026-12-24 · **Divisão de trabalho (decisão do autor):** Amy é
> responsável por design/documentação; o Google Antigravity é objetivo e faz
> a parte bruta (motor Umbra25D + implementação), a partir de pacotes
> fechados. No Antigravity **não** foi criada nem corrigida história ou
> personagem algum — lá só foi criado o motor Umbra25D (jogo 2D com visuais
> 3D/2.5D). `games/umbra_descent/` no repo do motor é **demonstração/prova
> do motor**, não GDD, não demo do Blood Song e não fonte de cânone.
>
> **Fontes deste pacote:** `o-que-falta-design-antigravity.md` (auditoria),
> `lista-passos-conclusao.md`, `especificacoes-motor/00–03`,
> `calculo-hits-hp.md`, `ficha-tecnica-estetica.md`,
> `validacao-umbra-descent.md` (enquadramento corrigido) e
> `retomada/04-level-qa.md`. Proposta está marcada como proposta; decisão
> do autor está marcada como tal. Onde um documento antigo diverge de um
> mais novo (ex.: Guardião 650 HP na retomada 04 × **850 HP** no cálculo
> hits×HP), vale o mais novo e a divergência é registrada, nunca resolvida
> em silêncio.

## Como usar este pacote

1. Execute os prompts **na ordem**. Um prompt só começa quando o anterior
   entregou a saída esperada e passou nos critérios de aceite.
2. Cada prompt tem um bloco `text` **autocontido para colar no
   Antigravity**. Cole o bloco inteiro, sem resumir. Os campos
   Objetivo/Entrada/Saída/Aceite/Testes ao redor do bloco são o contrato
   de conferência deste lado (Amy/autor) — o retorno é validado contra
   eles antes de liberar o prompt seguinte.
3. **Portão do autor:** nada de escala (Marcos 3–5) antes do playtest da
   fatia vertical 1–10 aceito pelo autor. Os prompts de escala estão no
   fim, resumidos e marcados **NÃO EXECUTAR** até o portão abrir.
4. Divergência entre o enunciado de um prompt e o código/dados reais:
   **registrar e parar para reportar**, nunca "corrigir" em silêncio.
5. Repositórios: fonte única do projeto =
   `Blvckbirdie/Symphony-of-Blood`; motor = `Blvckbirdie/umbra25d`
   (Umbra25D v1.1.0 pelo cânone; o CMake declara 1.1.1 — divergência a
   registrar no bootstrap, Prompt 1).

## Cânone travado (vale para todos os prompts; não renegociar)

- **151 fases em 5 estágios** · **5 heróis de nomes reais**: Alaric von
  Kreiger (aura vermelha), Roderick Arthurion (azul), Morgana Salem
  (roxa), Calenor Silvanthir (verde), Borin Stonefist (amarela) ·
  **45 lacaios** (9/estágio) · **10 cenários** (2/estágio) · **16 chefões**
  (humanos nas fases 30/60/90/120 — Senhor da Floresta, Sultão das
  Areias, Senhor do Castelo, Senhor do Submundo; Anjo Caído 130, Besta
  Primordial 140, **Drácula 150 em duas formas**, **Lúcifer 151 em duas
  formas**, humana depois demônio).
- **Android, iOS e PC jogáveis** (decisão final do autor 2026-12-24
  17:44 -03: "O jogo também pode ser jogado no pc"; PC é plataforma de
  lançamento/jogável, **não** só desenvolvimento/teste) · toque como
  entrada primária no mobile (gamepad Bluetooth opcional), teclado e
  gamepad remapeáveis no PC (mouse opcional só em menus) · 60 fps ·
  base 1920×1080 responsiva com áreas seguras · arte **gótica
  desenhada à mão**, traço Demon Slayer / dark cartoon · fatia vertical =
  **fases 1–10 com Alaric**, com portão do autor antes de escalar.
- **Critério visual de todas as superfícies** (autor, 2026-12-25, ao
  reprovar o menu do Prompt 3): menus, HUD, configuração, edição de
  habilidade/slots, loja, diálogos, morte/vitória e botões de toque
  seguem a **mesma amostra de traços dos personagens** (gótico à mão,
  Demon Slayer/dark cartoon, 2XKO/Arcane), com moldura desenhada à
  mão, textura pictórica visível, definição de contorno e contraste
  texto/fundo **≥ 4,5:1**; proibido painel quadrado chapado sem
  textura. Placeholder técnico **não é arte aprovada**; aprovação
  visual é do autor, por captura. Detalhe: ficha estética §7.1.
- **Tela do jogo — HUD e controles** (autor, 2026-12-25, ao avaliar o
  passe de arte de UI): menus e demais telas **aprovados** ("as demais
  coisas ficaram perfeitas", não refazer); HUD/controles **reprovados**
  por design amador sem textura/realismo. Régua de layout/acabamento =
  tela de controle do **Shadow Hunter**, sem copiar identidade/arte.
  Centro livre de habilidades; título da fase no centro no início e
  desaparece quando o jogo começa; HP/sangue mais realista e um pouco
  menor em moldura gótica com imagem do jogador/herói e imagem de
  perfil escolhível; movimento por **joystick/alavanca analógica**
  simulada, nunca setas. Detalhe: ficha estética §7.2; correção no
  Prompt 3.2.
- **Sistemas e telas — direção do autor** (2026-12-25, a partir das
  imagens do Shadow Hunter; detalhe em
  `docs/direcao-sistemas-telas-2026-12-25.md` e ficha estética §7.5):
  seleção de personagem na régua da referência, com **personagens bem
  característicos**; **equipamentos em 6 peças** (capacete, armadura do
  tórax, botas, anéis, colares, espada/arma) com melhoria por
  **matéria-prima**; **ouro** no topo e **outra moeda** para artefatos
  numa **loja mística** separada (nomes/fontes/preços a detalhar;
  economia **sem pay-to-win** continua travada); **PvP como modo
  previsto** (formato a detalhar, pós-portão, fora da fatia);
  **runas/órbita em três focos** — ataque (dano PvP × dano ao chefão ×
  ataque básico), defesa/resistência, drop rate/sorte — podendo focar
  tudo num deles (valores a detalhar); **cada fase com cerca de 3–4
  salas contínuas, sem tela de carregamento**, setinha "go" para a
  próxima sala e cenário contextualizado com a fase (fatia 1–10 mantém
  ensino/encontros/números; estrutura interna detalhada no Marco 2);
  controle modelo das imagens (§7.2) e **tempero Demon Slayer** em
  todas as telas. Nada disso autoriza escala antes do portão. Por determinação do
  autor em 2026-12-25, 17:24 -03 ("3.2 ele tem que ser para as seis
  novas propostas que nós colocamos aqui agora"), o Prompt 3.2 passa
  a entregar essas seis propostas como estrutura visual e de dados
  para aprovação por captura, junto do HUD/controles — sem economia,
  PvP ou sistemas completos, que seguem pós-portão.
- **Travessia de salas — vídeo de referência do autor** (2026-12-25,
  https://www.youtube.com/watch?v=LJub8o--5as; detalhe em
  `docs/direcao-sistemas-telas-2026-12-25.md` §6.1 e ficha §7.6): a
  troca entre as 3–4 salas é **contínua pelo limiar arquitetônico**
  (arco/vão de porta como moldura visual), **sem tela de carregamento
  nem fade**, com a **sala adjacente pré-carregada**; **HUD,
  cronômetro e momento do salto/dash preservados** ao cruzar;
  **indicador "GO" com seta na borda** quando a sala libera;
  continuidade de arquitetura/paleta entre salas; na sala do chefão o
  **HUD some para cinemática curta de apresentação** e volta com a
  barra do chefão. Ressalva: no vídeo não há porta física animada
  abrindo — a passagem é limiar/borda. Especificação de implementação
  nos Prompts 8/9 (Marco 2); o Prompt 3.2 entrega a estrutura visual
  do limiar/GO/cinemática e a prova estrutural mínima da travessia.
- **Veredito visual do Prompt 3.2 — distância da referência** (autor,
  2026-12-25, 18:06 -03; detalhe na ficha estética §7.7): o design e a
  animação do HUD/controles e das seis telas novas têm que ser **mais
  próximos dos links do Shadow Hunter** que ele mostrou — **muito
  distante ainda**. Visual reprovado; estrutura técnica do 3.2 válida;
  PRs #17/#18 não mergeiam como arte aprovada. Correção no **Prompt
  3.3** (aproximação visual/animação: personagens grandes e
  característicos com retratos dedicados dos 5 heróis e anel vazado,
  HUD/controles no acabamento da referência, cenário em camadas com
  arco gótico pintado, animação provada em sequência/GIF), sem refazer
  os menus aprovados no 3.1 e sem regredir a estrutura do 3.2.
- **Combate direcional**: neutro = 3 cortes (N-N-N), cima = lançador,
  frente = investida, baixo = esmagamento. Janela de combo fixa de
  **1,6 s** (decay/anti-spam rejeitado pelo cálculo). **Slots 1–3
  customizáveis + Slot 4 Ultimate** (barra de aura cheia). **Poção em
  ação própria** (botão/tecla dedicados, nunca menu), poção menor =
  **+35% do HP máximo**.
- **Hits×HP calculado** (sob delegação, `calculo-hits-hp.md`): HP dos 16
  chefões de **850 (Guardião da Floresta) a 8.400 (Lúcifer: 3.800 humana
  + 4.600 demônio)**; Drácula 7.350 (3.400 + 3.950); progressão de dano
  do herói ×1,00 → ×3,65; HP do herói 100 → 260. Multi-tick de contagem:
  Slot 1 = 4 hits, Slot 2 = 2, Ultimate = 8. Números de gameplay vivem
  nos CSV→JSON, **nunca hardcoded**.
- **Animação**: 1 GIF por movimento casado ao controle que o dispara;
  folha de 12 quadros; proporção travada; hierarquia de 517 GIFs (180
  principais + ~112 chefões + 225 lacaios); GIF é prévia de timing, folha
  transparente é a fonte para o motor. Estado relatado em 2026-12-24:
  452 GIFs (principais 180/180, chefões 112/112, lacaios 160/225).

## O QUE NÃO FAZER (global — vale para todos os prompts)

1. **Não inventar história, personagens, nomes, golpes, lacaios, chefões
   ou cenários.** O que não estiver nos arquivos de entrada é pendência a
   reportar, não lacuna a preencher com invenção.
2. **16 chefões, não 8.** Os 8 chefões de nomes inventados que existem no
   código do motor/demonstração são resíduo a remover/ignorar, nunca
   cânone. Idem elenco antigo (Libras, Príncipe, Elfa, Anão Guerreiro,
   Seraphina): substituído pelos 5 nomes reais; resíduo é erro.
3. **Não escalar antes do portão.** Sem o playtest da fatia 1–10 aceito
   pelo autor, proibido produzir fases 11–151, heróis 2–5 jogáveis,
   cenários 3–10 ou qualquer conteúdo em escala.
4. **Não usar sprites do Copilot** nem qualquer arte gerada fora do traço
   aprovado como referência ou asset. Placeholder só no formato final
   (atlas+sidecar, fonte-atlas, strings por chave) e marcado como
   placeholder.
5. **Não trocar de motor.** Nada de Godot/Unity/outro engine; nada de
   resíduo Godot (`res://`, `.tscn`) em dados ou código. O jogo roda no
   **Umbra25D** (C++23, Vulkan 1.3, ECS, física 120 Hz).
6. **Não reaproveitar `games/umbra_descent/` como base do jogo** sem
   auditoria contra o cânone item a item (`andamento/validacao-umbra-descent.md`,
   checklist C-01…C-16). É demonstração do motor.
7. **Não alterar cânone nem números de gameplay** para "fazer caber".
   Número errado ou ausente = reportar com arquivo:linha.
8. **Não regredir o motor**: `ctest` sem regressão é bloqueante — total
   de checks **≥ 17.359** (piso registrado na validação do Prompt 3.2,
   `andamento/validacao-prompt3-2-hud-seis-propostas.md`, a vigorar com o
   merge das PRs #17 e #18 do umbra25d; na `main` atual o piso mergeado é
   10.987; o piso só pode subir) e 0 falhas, em todo
   prompt que toca o motor. Toda API nova nasce com teste.
9. **Não mover a trave dos critérios** depois de medir (vale sobretudo
   para o spike mobile): critério escrito antes é o critério julgado.
10. **Android, iOS e PC são as plataformas do jogo** (decisão final
    do autor 2026-12-24 17:44 -03). Não tratar PC como só bancada de
    desenvolvimento nem adiar iOS como "decisão posterior": o backend
    iOS (Metal ou camada de tradução) é confirmado com evidência no
    bootstrap (Prompt 1) e o spike (Prompt 4) cobre as três
    plataformas — spike mobile Android+iOS **e** verificação de PC
    jogável (janela/tela cheia, teclado/gamepad, save, 60 fps), sem
    uma validar a outra. Mesmo conteúdo/números nas três; diferença
    só de empacotamento, entrada, janela/tela e otimização. Ver
    `docs/decisoes-2026-12-24/plataforma-mobile.md`.

## Decisões fechadas sob delegação (2026-12-24) — não são pendências

Grau de sangue, fontes, narrativa (issue 8) e critérios do portão foram
gerados por delegação expressa do autor e valem como decisão:
`docs/decisoes-2026-12-24/grau-de-sangue.md` (sangue estilizado pintado,
escala S0–S4, overlay sobre sprite limpo), `fontes.md` (Grenze Gotisch /
Alegreya Sans / Alegreya / Inter tabular, OFL-1.1 pt-BR),
`narrativa-issue8.md` (fusão fragmentos/ritual, Drácula segura a porta,
Calenor guardiã do selo, Mary/Salem definitivos) e
`portao-fatia-vertical.md` (critérios objetivos; veredito é do autor).

## Pendências do autor (listadas sem inventar; placeholder onde indicado)

| # | Pendência | Placeholder / comportamento até decidir | Bloqueia |
|---|---|---|---|
| P-A1 | Aparelhos de referência Android **e** iOS (modelo, SO, GPU) + PC de referência (GPU/SO) + piso gráfico aceitável | Spike mobile (Prompt 4) faz só o bootstrap e para sem aparelho real; emulador/simulador não valida. Verificação de PC jogável anda em paralelo e não aprova o mobile. Faixa proposta em `docs/decisoes-2026-12-24/plataforma-mobile.md` | Fechar Marco 0 / portão |
| P-A5 | Fraquezas por aura | **Nenhuma** fraqueza exigida ou premiada; Guardião sem fraqueza a fogo (já corrigido nos dados) | Fichas/HUD se entrar |
| P-A6 | Entrada/desbloqueio dos heróis 2–5 (fase, acampamento, menu de grupo) | Só Alaric jogável; heróis 2–5 como identidade `pendente` nos dados, sem números inventados, sem seleção jogável | Marco 4 |
| P-A7 | Mecanismo de progressão/economia que entrega dano/HP (fragmentos, equipamento, nível), bolsa de poções, dificuldades | Razões calculadas entram como dado (`dados/progressao.csv`); mecanismo não é inventado | Marco 3 |
| P-A8 | Slow-mo/hitstop finais (propostas calibradas: slow-mo 0,8 s a 0,30×; hitstop 35/60/90/140 ms) | Valores propostos como dado editável, calibrados no playtest de feel | Feel final |
| P-A10 | Destino de `games/umbra_descent/` e marcos de combo 10/25/50/100 como fonte única | Não reaproveitar sem auditoria; marcos 10/25/50/100 nos dados/HUD | Limpeza |

## Mapa de caminhos no repo (estado esperado pós-consolidação)

Fonte única: `Blvckbirdie/Symphony-of-Blood`. Após o Pacote 0, os prompts
referenciam estes caminhos (se um caminho não existir, é divergência do
Pacote 0 — reportar, não procurar substituto por conta própria):

| Caminho | Conteúdo | Origem |
|---|---|---|
| `docs/retomada-2026-12-24/01–06-*.md`, `docs/retomada-2026-12-24/lista-passos-conclusao.md` | Análise da retomada, passos até a conclusão | PR #10 |
| `docs/propostas/fichas-chefoes-100-110-130-140.md` | Fichas dos chefões 100/110/130/140 | PR #11 |
| `docs/propostas/issue-8-propostas-narrativas.md` | Propostas narrativas originais (fechadas sob delegação — ver `docs/decisoes-2026-12-24/narrativa-issue8.md`) | PR #11 |
| `referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md` | Ficha técnica estética (traço, paleta, animação, UI) | PR #12 |
| `docs/propostas/calculo-hits-hp.md` | Cálculo hits×HP (HP 850…8.400, progressão) | PR #13 |
| `andamento/validacao-umbra-descent.md` | Auditoria da demonstração do motor (C-01…C-16) | PR #14 |
| `docs/umbra25d/especificacoes-motor/00-indice.md` … `03-spike-mobile-android.md` | Especificações das extensões do Marco 0 | PR #15 |
| `docs/propostas/dados-alem-da-fatia/` (`dados/`, `ferramentas/`) | Dados além da fatia **como proposta testada** (151 fases em estrutura) — não promover sem decisão | PR #16 |
| `docs/propostas/fichas-lacaios-estagios-2-5.md` | Fichas dos 36 lacaios dos Estágios 2–5 | PR #17 |
| `docs/propostas/revisao-chefoes-cavaleiro-castelo-submundo.md` | Revisão Cavaleiro Amaldiçoado / Senhor do Castelo / Senhor do Submundo | PR #17 |
| `dados/herois.csv`, `inimigos.csv`, `ataques.csv`, `chefoes.csv`, `fases.csv`, `fase_ondas.csv`, `progressao.csv` | Dados migrados ao cânone (5 heróis, 45 lacaios, 16 chefões, fatia 1–10) | PR da migração CSV |
| `ferramentas/csv_para_umbra.py`, `validar_pacote.py`, `esquemas.py`, `exemplos/`, `exemplos-saida-ok/` | Pipeline CSV→JSON + validador + exemplos ok/quebrado | PR da migração CSV |
| `andamento/` | Status do projeto (atualizar a cada marco) | repo |

Motor: `Blvckbirdie/umbra25d` — código em `include/umbra/…`, `src/…`,
`shaders/…`; demonstração em `games/umbra_descent/` (só referência).

## Sequência resumida

```text
Pacote 0  Consolidação (Amy/autor) → Prompt 0.2 verificação de entrada
Marco 0   Prompt 1 bootstrap/inventário → Prompt 2 flipbook 2D
          → Prompt 3 texto/UI pt-BR → Prompt 3.1 arte de UI
          → Prompt 3.2 HUD/controles + seis propostas (estrutura visual/dados)
          → Prompt 3.3 aproximação visual/animação à referência
            (visual do 3.2 reprovado pelo autor por distância)
          → Prompt 4 spike Android+iOS + PC jogável
Marco 1   Prompt 5 Alaric jogável → Prompt 6 slots/Ultimate/poção/HUD
          → Prompt 7 arena + playtest de feel (ajuste só de números)
Marco 2   Prompt 8 fases 1–9 → Prompt 9 fase 10 / Guardião
          → Prompt 10 menus/save/áudio P0 da fatia
          → Prompt 11 build de playtest + evidências do portão
PORTÃO    Playtest da fatia aceito pelo autor. Sem portão, para aqui.
Escala    Prompt 12 Marco 3 · Prompt 13 Marco 4 · Prompt 14 Marco 5
          (resumidos; só após o portão, com design de cada marco fechado)
```

Total: **19 prompts** (0.1, 0.2, 1–14, 3.1, 3.2, 3.3).

---

# Pacote 0 — Consolidação (antes de enviar qualquer prompt ao Antigravity)

Estado esperado: fonte única no cânone novo. Sem merge, o Antigravity
lê documento velho (elenco antigo, 8 chefões, Godot) e constrói errado.

## Prompt 0.1 — Checklist de consolidação (Amy/autor; NÃO colar no Antigravity)

- **Objetivo:** deixar o Symphony-of-Blood no estado do mapa de caminhos
  acima e os assets da fatia acessíveis.
- **Entrada:** PRs #10–#17 abertas sem merge; branch da migração CSV
  pronta (`retomada/migracao-csv-issue-4`, título/corpo prontos,
  aprovação expirada); manifesto de animação divergente da contagem real
  (452 GIFs na conversa compartilhada, zero binários no repo).
- **Saída esperada / checklist:**
  1. Revisar e mergear as PRs **#10–#17** (análise, fichas + issue 8,
     ficha estética, hits×HP, validação do motor, especificações, dados
     além da fatia, conteúdo). Ordem sugerida da auditoria: **migração
     CSV antes de promover dados além da fatia** (PR #16 é proposta; não
     vira dado oficial por merge).
  2. Abrir e mergear a **PR da migração CSV** (issue 4): `dados/` com
     5 heróis de nomes reais, 45 lacaios, 16 chefões (Guardião 850 HP,
     limiares 0.65|0.35), `dados/progressao.csv`, `ferramentas/` com
     validador que reprova ID supersedido e resíduo Godot.
  3. **Assets da fatia acessíveis** ao Antigravity no caminho combinado:
     GIFs/folhas do Alaric, dos 7 lacaios da fatia (Galho-Vivo,
     Sapo-Gigante Venenoso, Névoa-Espectral, Raiz-Subterrânea,
     Inseto-Carne, Espírito da Árvore Morta, Cascudo Apodrecido), do
     Guardião da Floresta e dos cenários 1–2; manifesto de animação
     reconciliado arquivo a arquivo; imagem-mãe aprovada nomeada.
  4. Atualizar `andamento/` com o estado pós-merge.
- **Critérios de aceite verificáveis:** todos os caminhos do mapa existem
  no repo; `ferramentas/validar_pacote.py dados` → 0 erros, exit 0;
  `ferramentas/csv_para_umbra.py dados <saida>` → exit 0 e idempotente
  (2ª execução, hashes idênticos); exemplo quebrado reprova com os erros
  plantados; busca textual no repo sem resíduo de cânone antigo em
  `dados/`/`ferramentas/` (Libras, `.tscn`, `res://`, fraqueza a fogo do
  Guardião).
- **Testes:** pipeline acima + conferência do manifesto contra os
  arquivos de asset da fatia.

## Prompt 0.2 — Verificação de entrada (Antigravity, somente leitura)

- **Objetivo:** provar que o Antigravity está lendo a fonte certa, no
  cânone novo, antes de escrever qualquer código.
- **Entrada:** Symphony-of-Blood pós-Pacote 0; repo do motor.
- **Saída esperada:** relatório de verificação (nenhum diff de código).
- **Critérios de aceite:** relatório confirma, com caminho/commit, cada
  item do bloco; qualquer ausência/divergência listada e trabalho parado.
- **Testes:** nenhum código; comandos de busca/validação citados com
  saída.

```text
Blood Song — verificação de entrada (somente leitura, não codifique nada).

Contexto travado: jogo hack and slash 2D gótico jogável em Android, iOS e PC (toque primário no mobile; teclado/gamepad no PC; gamepad Bluetooth opcional no mobile), motor
Umbra25D (repo Blvckbirdie/umbra25d, C++23, Vulkan 1.3, ECS, física
120 Hz). Fonte única do projeto: Blvckbirdie/Symphony-of-Blood.
Cânone: 151 fases/5 estágios, 5 heróis (Alaric von Kreiger, Roderick
Arthurion, Morgana Salem, Calenor Silvanthir, Borin Stonefist),
45 lacaios, 10 cenários, 16 chefões (humanos 30/60/90/120, Drácula 150
e Lúcifer 151 em duas formas), fatia vertical fases 1–10 com Alaric e
portão do autor antes de escalar. games/umbra_descent/ no repo do motor
é demonstração do motor, não o jogo nem fonte de cânone.

Confirme e reporte, com caminho e commit-base de cada repo:
1) No Symphony-of-Blood existem: docs/retomada-2026-12-24/,
docs/propostas/ (fichas-chefoes-100-110-130-140.md,
issue-8-propostas-narrativas.md, calculo-hits-hp.md,
fichas-lacaios-estagios-2-5.md,
revisao-chefoes-cavaleiro-castelo-submundo.md, dados-alem-da-fatia/),
docs/umbra25d/especificacoes-motor/00-indice.md a
03-spike-mobile-android.md,
referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md,
andamento/validacao-umbra-descent.md, dados/ (herois, inimigos,
ataques, chefoes, fases, fase_ondas, progressao em .csv) e
ferramentas/ (csv_para_umbra.py, validar_pacote.py, esquemas.py).
2) dados/ está no cânone novo: 5 heróis de nomes reais, 45 lacaios,
16 chefões, Guardião da Floresta com 850 HP e limiares 0.65|0.35,
Lúcifer com 8400 HP. Rode o validador e o pipeline de ferramentas/
e cole a saída (esperado: validador 0 erros/exit 0; pipeline exit 0,
idempotente). Busque resíduo de cânone antigo em dados/ e
ferramentas/ (Libras, Seraphina, .tscn, res://) e reporte o resultado.
3) No repo do motor: commit-base, versão declarada no CMake e build
release limpo no desktop (só confirmar que compila; inventário
detalhado é o próximo prompt).

Não invente história/personagens/nomes; 16 chefões, não 8; não troque
de motor; não escale além da fatia 1–10. Se algo faltar ou divergir,
liste a divergência e pare — não corrija em silêncio nem procure
substituto por conta própria.

Entregue: relatório de verificação item a item com evidência
(caminho/commit/saída de comando) e lista de divergências, se houver.
```

---

# Marco 0 — Extensões do motor (bootstrap, flipbook, texto/UI, spike Android+iOS+PC)

Ordem: Prompt 1 (bootstrap comum) → Prompts 2 e 3 (podem andar em
paralelo; compartilham o quad texturizado — nunca dois caminhos de quad)
→ Prompt 4 assim que houver recorte mínimo (personagem flipbook + HUD
com texto). Se o spike falhar, a fatia vertical não começa até o autor
decidir o piso — é para isso que ele está no Marco 0.

## Prompt 1 — Bootstrap e inventário de APIs reais do Umbra25D

- **Objetivo:** confirmar no código o que o inventário afirma, fixar o
  commit-base e o piso do `ctest`, antes de qualquer gameplay.
- **Entrada:** `docs/umbra25d/especificacoes-motor/00-indice.md` (§
  diagnóstico e regras fechadas) e os bootstraps dos pacotes 01–03;
  `andamento/validacao-umbra-descent.md` (C-01…C-16).
- **Saída esperada:** relatório de inventário com arquivo:linha; nenhum
  código novo.
- **Critérios de aceite:** os 10+10+9 itens de bootstrap dos pacotes
  01/02/03 confirmados ou marcados divergentes com evidência; total real
  de checks do `ctest` registrado como piso bloqueante (esperado
  ≥ 10.097); divergência de versão CMake 1.1.1 × cânone 1.1.0 registrada.
- **Testes:** build `release` limpo; `ctest --preset release` com total
  e falhas reportados; smoke headless dos executáveis existentes.

```text
Blood Song — Marco 0, Prompt 1: bootstrap e inventário de APIs reais do
motor Umbra25D (Blvckbirdie/umbra25d, C++23, Vulkan 1.3, ECS, física
120 Hz). Não implemente nada neste prompt; não implemente gameplay.

Leia primeiro, no repo Blvckbirdie/Symphony-of-Blood:
docs/umbra25d/especificacoes-motor/00-indice.md e as seções de
bootstrap (seção 1) de 01-flipbook-2d.md, 02-texto-ui-localizacao.md e
03-spike-mobile-android.md; e andamento/validacao-umbra-descent.md
(games/umbra_descent/ é demonstração do motor, não o jogo).

Confirme no código atual e reporte com arquivo:linha, marcando cada
item como CONFIRMADO ou DIVERGENTE (com o fato real):
1) Commit-base do trabalho; versão no CMake (esperado divergir:
1.1.1 no CMake × 1.1.0 no cânone — registre, não "corrija").
2) Build release limpo e ctest --preset release: total real de checks
(esperado ≥10.097) e número de falhas. Esse total vira o piso
bloqueante de todos os prompts seguintes; ele só pode subir.
3) Flipbook: SpriteDrawCmd (include/umbra/rhi/Rhi.hpp) e ausência de
retângulo UV; caminho texel-a-texel no Vulkan
(src/rhi/VulkanSwapchain.cpp) com vértices/frame medidos para um
sprite 512×512; shader dormente shaders/gbuffer_sprite25d.vert
(uUvRect) reaproveitável ou não; limites do PngCodec para atlas até
2048×2048; MultiLayerSprite25D/BakedSpriteSheet25D existentes; como
registrar componente no ECS; relógio de simulação de 120 Hz; backend
software headless.
4) Texto/UI: fonte bitmap 5×7 (src/rhi/HudRenderer.cpp e duplicata no
editor) e como acentos quebram; o que o HudRenderer desenha hoje e
suas strings literais; overlay RGBA8 tela cheia rasterizado em CPU e
enviado à GPU todo frame, com custo medido; CharacterInput atual e
ausência de ações de menu/slots/poção/pausa/remapeamento;
GameFlowState; onde persistem idioma/configurações no save versionado
com CRC32.
5) Mobile: IWindow/GlfwWindow e ausência de ciclo de vida/área
segura/orientação/diretórios do app; onde GLFW é lido; requisitos
Vulkan exatos (1.3, dynamicRendering, synchronization2, HDR RGBA16F,
passes, present) e onde são exigidos; costura AudioDevice para
AAudio; save e o que muda para diretório do app/assets no APK; o que
desligar no Android (editor, hot-reload, baker, GLFW/ALSA/WinMM) e se
SdlGpuBackend é stub; como o SPIR-V embarca.

Regras: não invente história/personagens/nomes (16 chefões, não 8);
não troque de motor; não escale além da fatia 1–10; divergência com
este enunciado é registrada, nunca corrigida em silêncio.

Entregue: relatório de inventário item a item (arquivo:linha,
CONFIRMADO/DIVERGENTE), commit-base, saída resumida do build e do
ctest (total de checks = piso bloqueante) e lista de divergências.
Sem esse relatório aprovado, nenhum prompt seguinte começa.
```

## Prompt 2 — Flipbook 2D (atlas + sidecar, dano localizado, 60 fps)

- **Objetivo:** arte gótica à mão animada em tela a 60 fps, orientada a
  dados, sem tocar no gameplay. Lacuna bloqueante nº 1 do motor.
- **Entrada:** `docs/umbra25d/especificacoes-motor/01-flipbook-2d.md`
  (inteiro, incl. contrato do sidecar §3.1 e orçamento §3.4);
  `referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md` (§5
  animação); assets da fatia do Pacote 0 ou placeholder no formato
  final; relatório do Prompt 1.
- **Saída esperada:** extensão mínima no repo do motor (dados de clip,
  `FlipbookClip`/`FlipbookPlayer`, quad texturizado com `uv_rect`,
  conversor offline folha/GIF→atlas+sidecar, mecanismo de dano
  localizado) + relatório com números.
- **Critérios de aceite:** os 7 itens da §4 da especificação — clip de
  12 quadros em loop/once/ping-pong com eventos nos ticks exatos;
  render headless e Vulkan com pivô correto e flip espelhando
  sockets/regiões; **6 vértices por sprite** medidos por contador;
  conversor aceita folha válida e reprova proporção destravada/clip sem
  `control`; hit sintético resolve a `hurt_region` correta (normal e
  espelhado); cena de referência (herói + 12 lacaios placeholder) a
  60 fps, P95 ≤ 16,7 ms; caminho legado texel-a-texel só para sprites
  procedurais pequenos, com teto e aviso.
- **Testes:** novos testes no `ctest` (avanço/duração irregular, modos
  de loop, eventos, `finished()`, `set_speed`, validação de sidecar,
  região de dano, vértices com `uv_rect`); **`ctest` sem regressão,
  bloqueante: total ≥ 10.097 checks** (ou ≥ piso do Prompt 1) e 0
  falhas; smoke headless antes/depois.
- **Decisão ligada:** grau de sangue fechado sob delegação (`docs/decisoes-2026-12-24/grau-de-sangue.md`) — mecanismo implementa a escala S0–S4 e o overlay de ferida
  teto visual; nenhuma arte de ferida em escala.

```text
Blood Song — Marco 0, Prompt 2: extensão mínima de flipbook 2D do
motor Umbra25D (Blvckbirdie/umbra25d). Não implemente gameplay.

Leia e siga docs/umbra25d/especificacoes-motor/01-flipbook-2d.md no
repo Blvckbirdie/Symphony-of-Blood — ela é a especificação completa
(contrato do sidecar, API mínima, orçamento, aceite). Pré-condição:
relatório de bootstrap do Prompt 1 aprovado (commit-base e piso do
ctest registrados; piso bloqueante = 10.097 checks, 0 falhas —
7.968 umbra_tests + 2.129 umbra_descent_tests). Se o código divergir
da especificação, registre e pare para reportar.

Correções do bootstrap (validadas em 2026-12-24, ver
andamento/validacao-prompt1-bootstrap.md):
- shaders/gbuffer_sprite25d.vert/.frag NÃO é drop-in: espera 3 MRTs
  deferred e o pipeline Vulkan ativo é Forward+ HDR
  single-attachment (R16G16B16A16_SFLOAT + D32_SFLOAT). Não ative o
  passe deferred para isto; escreva o shader de flipbook novo no
  estilo vk_* do pipeline ativo, reaproveitando só o conceito de
  uUvRect. O par gbuffer_* fica intocado.
- NÃO carregue atlas pelo load_multilayer_sprite_png: ele expande
  para 56 B/px (um atlas 2048×2048 viraria ~234,9 MB em RAM).
  Atlas entra como textura RGBA8 direto (16 MB em 2048×2048) pelo
  caminho de upload de textura; MultiLayerSprite25D continua só
  para sprite procedural/pequeno. Limite prático: atlas ≤2048×2048,
  ≤4 atlas residentes na fatia (≤64 MB RGBA8).

Cânone de animação: 1 GIF por movimento casado ao controle que o
dispara; folha de 12 quadros; proporção travada entre quadros do
mesmo clip; cadência irregular por quadro (duration_ticks em ticks de
120 Hz, não fps global); GIF é prévia de timing, folha transparente é
a fonte; runtime nunca decodifica GIF; 60 fps, 1920×1080 responsivo,
Android, iOS e PC jogáveis; toque primário no mobile, teclado/gamepad no PC.

Implemente somente a menor extensão da especificação:
a) Dados: atlas PNG (albedo; normal/DRMO/emissive opcionais via
PngCodec, ≤2048×2048) + sidecar JSON versionado por clip (subject,
movement, control obrigatório, canvas, pivot 0.5/1.0 terrestres e
centro para voadores, loop loop|once|ping_pong, frames[] com rect,
duration_ticks, events nomeados como hit_on/footstep, sockets e
hurt_regions nomeadas por quadro).
b) Tipos em include/umbra/art/Flipbook.hpp: FlipbookClip e
FlipbookPlayer determinístico em ticks de 120 Hz (play/pause/resume/
set_speed/tick/current_frame/finished), componente ECS registrável,
sem alocação no tick.
c) Desenho: uv_rect no SpriteDrawCmd e UM quad texturizado por sprite
(6 vértices) nos backends Vulkan (shader novo estilo vk_* no Forward+
ativo, cache/agrupamento por atlas) e software. O caminho texel-a-texel fica só para sprites procedurais
pequenos, com teto explícito de vértices e aviso em log. Medição do
bootstrap: um sprite 512×512 a 34% de cobertura custa 22.269 quads /
133.614 vértices e 103 ms P50 (Lavapipe) — o caminho legado NÃO serve
para personagem/cenário nem para ghosts/afterimages (também
texel-a-texel hoje); teto do legado deve ficar ordens abaixo disso e
ghost/afterimage usa o quad flipbook com alpha.
d) Conversor offline folha transparente/GIF de prévia →
atlas+sidecar, com validador que reprova proporção destravada, quadro
fora do atlas, duração ≤0 e clip sem control.
e) Dano localizado (mecanismo, sem arte de ferida): resolver o ponto
de impacto no quadro atual, respeitando flip/pivô, para a
hurt_region nomeada e emitir evento {regiao, forca, angulo, ponto}.
O grau de sangue já está decidido (docs/decisoes-2026-12-24/
grau-de-sangue.md: estilizado escuro, escala S0–S4, overlay sobre
sprite limpo) — implemente o mecanismo compatível com essa escala,
sem produzir arte de ferida em escala neste prompt.

Fora de escopo: blend entre clips, IK 2D, editor de animação,
gameplay, arte final. Placeholder no formato final basta; proibido
sprite do Copilot ou fora do traço gótico à mão aprovado. Não
invente personagens/nomes; não troque de motor.

Aceite (todos, com evidência): clip de teste de 12 quadros em
loop/once/ping_pong com eventos nos ticks exatos (teste unitário
determinístico); render headless (software) e no swapchain Vulkan com
pivô no chão e flip espelhando sockets/regiões; vértices por sprite
= 6 medidos por contador, independente do tamanho do quadro;
conversor aceita folha válida e reprova os casos ruins nomeados; hit
sintético resolve a região de dano correta (normal e espelhado);
cena de referência (herói + 12 lacaios placeholder animados) a
60 fps sustentados no desktop, P95 de frame ≤16,7 ms, com números.

Testes: novos no ctest para avanço/duração irregular, modos de loop,
eventos, finished, set_speed, validação de sidecar, região de dano e
vértices com uv_rect. ctest SEM REGRESSÃO é bloqueante: total de
checks ≥10.097 e 0 falhas. Smoke headless dos
executáveis existentes antes/depois.

Entregue: diff da extensão, saída do ctest (total antes/depois),
números de vértices e frame time da cena de referência, lista do que
ficou fora de escopo e divergências encontradas. Não altere cânone,
números de gameplay nem o caminho legado além do teto de vértices.
```

## Prompt 3 — Texto/UI/menus/localização pt-BR

- **Objetivo:** menu, HUD, diálogos e strings localizáveis com acentos
  pt-BR, navegáveis por teclado/gamepad/toque, sem rasterizar tela
  cheia em CPU a cada frame. Lacuna bloqueante nº 2.
- **Entrada:** `docs/umbra25d/especificacoes-motor/02-texto-ui-localizacao.md`
  (inteiro); ficha técnica estética §7 (UI/HUD); relatório do Prompt 1;
  quad texturizado do Prompt 2 (se o Prompt 2 ainda não pousou, esta
  extensão define o quad mínimo compartilhado — nunca dois caminhos).
- **Saída esperada:** fonte-atlas offline, texto mínimo, UI
  immediate-mode enxuta, localização por chave, botões de toque +
  ações semânticas, HUD da fatia refeito sobre o sistema novo.
- **Critérios de aceite:** os 7 itens da §4 da especificação — menu +
  pausa + diálogo com "Ação", "Lúcifer", "poção", "Guardião da
  Floresta" corretos, headless e desktop; navegação completa sem
  mouse e por toque simulado; pseudo-locale (+~40%) sem recompilar
  gameplay; validador reprova chave faltante/órfã/placeholder
  divergente e não há string literal nova de UI no diff; HUD em 16:9
  e ~19,5:9 com âncoras seguras (margem ≥ 48 px), texto ≥ 20 px em
  1080p, custo de frame medido sem upload de tela cheia por frame;
  botões de toque **≥ 64×64 px** configuráveis e persistidos, poção
  por botão próprio/tecla/gamepad; fonte 5×7 só em debug/editor.
- **Testes:** novos no `ctest` (UTF-8 válido/acentuado/inválido,
  medida/quebra/alinhamento, tabela de strings, foco/navegação,
  escala/âncora, persistência); **`ctest` sem regressão ≥ 10.097
  checks**, 0 falhas; smoke headless + capturas das telas de teste.
- **Decisão ligada:** fontes fechadas sob delegação (`docs/decisoes-2026-12-24/fontes.md`: Grenze Gotisch/Alegreya Sans/Alegreya/Inter, OFL-1.1) — sem placeholder
  licenciado pelo mesmo pipeline.

```text
Blood Song — Marco 0, Prompt 3: extensão mínima de texto/UI/menus/
localização pt-BR do motor Umbra25D (Blvckbirdie/umbra25d). Não
implemente gameplay nem arte final.

Leia e siga docs/umbra25d/especificacoes-motor/02-texto-ui-
localizacao.md no repo Blvckbirdie/Symphony-of-Blood — especificação
completa. Pré-condição: bootstrap do Prompt 1 aprovado. Texto e UI
desenham pelo mesmo quad texturizado do flipbook (uv_rect, Prompt 2);
se ele ainda não pousou, defina o quad mínimo compartilhado aqui —
nunca dois caminhos de quad. Divergência com a especificação:
registre e pare para reportar.

Cânone de UI: interface desenhada à mão (placeholder desenhado basta
nesta etapa), cor de destaque = aura do herói, base 1920×1080
responsiva, margem segura ≥48 px, paisagem obrigatória no mobile,
botões de toque ≥64×64 px em 1080p configuráveis (tamanho/opacidade/
espelhado p/ canhotos), ação de POÇÃO própria. HUD da fatia: retrato,
vida, barra de aura, combo com marcos 10/25/50/100, Slots 1–4 com véu
de recarga, barra do chefão com nome e marcas de fase 65%/35%,
indicador de poções.

Implemente somente a menor extensão da especificação:
a) Fonte-atlas gerada offline (ferramenta de build): atlas PNG +
métricas a partir de fonte licenciada PLACEHOLDER (a fonte gótica
final é decisão pendente do autor; troca pelo mesmo pipeline, sem
mudar código), cobrindo pt-BR completo (áàâãéêíóôõúç maiúsculas e
minúsculas, pontuação, dígitos). Duas fontes: título gótico e
leitura. Runtime só decodifica UTF-8 → codepoint → quad; sem
FreeType no aparelho.
b) Texto mínimo: medir, quebrar linha por largura, alinhar
esq/centro/dir, escala a partir de 1920×1080 com mínimo de 20 px em
1080p, cor/alpha/contorno. UI como quads na GPU — proibido
rasterizar+enviar tela cheia em CPU a 60 fps (upload só-quando-sujo
só se medido e justificado no relatório).
c) UI immediate-mode enxuta na camada de jogo: painel, rótulo,
botão/lista com foco por teclado/gamepad/toque, âncoras seguras,
escala responsiva (16:9, ~19,5:9, retrato com aviso de paisagem).
Telas da fatia: principal, pausa, opções, mapa/seleção, morte,
vitória e caixa de diálogo (nome, texto com quebra, avançar, retrato
opcional). HUD da fatia refeito sobre isso.
d) Localização por chave desde o dia 1: CSV fonte → arquivo gerado
chave → pt-BR, placeholders nomeados, validador que reprova chave
faltante/órfã/placeholder divergente; código só referencia chave;
diálogos são dados por chave; texto em imagem é proibido; migrar as
strings literais atuais do HUD para chaves; pseudo-locale de teste
(acentos + ~40% de expansão) gerado automaticamente.
e) Ações semânticas únicas (mover, pular, atacar, esquivar, slots
1–4, POÇÃO em ação própria, pausa, confirmar, cancelar) produzidas
por teclado, gamepad e botões de toque virtuais: direcional à
esquerda; ataque grande, pulo, esquiva, Slots 1–4 em arco à direita
(ícones são os botões) e poção em botão próprio; desenho ≥64×64 px,
área de toque maior que o desenho; configuração persistida; botões
só aparecem com toque. Gameplay/UI nunca leem GLFW/dedo direto.
(Multitouch do SO é provado no spike, Prompt 4; aqui toque é
testável com ponteiro simulando dedo.)
f) Persistência de idioma/configuração: o save v1 atual rejeita
chave desconhecida e version != 1 (bootstrap) — implemente save v2
com migração do v1 ou arquivo de configuração dedicado com CRC32,
com teste de migração e de arquivo corrompido. Não force chave nova
no v1.

Fora de escopo: editor de UI, temas genéricos, loja/runas, arte
final de molduras, gameplay. Não invente textos de história novos:
strings de teste usam as chaves de exemplo da especificação. Não
troque de motor; 16 chefões, não 8.

Aceite (todos, com evidência): menu+pausa+diálogo com "Ação",
"Lúcifer", "poção", "Guardião da Floresta" corretos, headless e
desktop; navegação completa sem mouse (teclado e gamepad) e por
toque simulado; troca pt-BR → pseudo-locale sem recompilar gameplay,
sem estourar layout; validador reprova os casos ruins nomeados e não
há string literal nova de UI no diff; HUD em 16:9 e ~19,5:9 com
âncoras seguras e custo de frame da UI medido sem upload de tela
cheia por frame; botões de toque ≥64 px configuráveis e persistidos
após reiniciar, poção disparável por botão próprio/tecla/gamepad;
fonte 5×7 restrita a debug/editor.

Testes: novos no ctest para UTF-8 (válido/acentuado/inválido),
medida/quebra/alinhamento, tabela de strings, foco/navegação,
escala/âncora e persistência de configuração. ctest SEM REGRESSÃO
bloqueante: total ≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas.
Smoke headless antes/depois, com capturas das telas de teste.

Entregue: diff, saída do ctest (total antes/depois), capturas
headless das telas acentuadas, números de custo de frame da UI,
lista do fora de escopo e divergências. Não altere cânone nem
números de gameplay.
```

## Prompt 3.1 — Passe de arte de UI (correção visual do Prompt 3)

- **Objetivo:** corrigir o visual reprovado pelo autor no Prompt 3
  (menu quadrado, sem textura/definição/contraste) sobre a base
  técnica aprovada e mergeada (PR #15 do umbra25d), aplicando o
  critério visual de todas as superfícies (ficha estética §7.1).
- **Entrada:** ficha técnica estética §1/§7/§7.1; pilares de design;
  `andamento/validacao-prompt3-texto-ui.md` (veredito técnico × visual).
- **Saída esperada:** atlas de UI desenhado no traço do jogo e todas
  as telas/HUD no critério, mais estrutura visual de edição de
  habilidade e loja; capturas antes/depois para aprovação do autor.
- **Critérios de aceite:** contraste texto/fundo ≥ 4,5:1 medido por
  tela; nenhum painel quadrado chapado sem textura; estados de botão
  distinguíveis; pseudo-locale intacto; custo de UI sem upload tela
  cheia; **aprovação visual final é do autor** sobre as capturas.
- **Testes:** `ctest` sem regressão **≥ 10.987 checks**, 0 falhas.

```text
Blood Song — Marco 0, Prompt 3.1: passe de arte de UI sobre a base
técnica do Prompt 3 (Umbra25D, Blvckbirdie/umbra25d). Não implemente
gameplay, não refaça a base técnica e não altere números de combate.

Contexto e veredito que motiva este prompt: o Prompt 3 foi APROVADO
na técnica e mergeado (PR #15 do umbra25d) — texto/UI/localização
pt-BR em quads GPU pelo caminho do flipbook, overlay CPU eliminado,
ctest 10.987 checks, 0 falhas. O VISUAL do menu foi REPROVADO pelo
autor, nas palavras dele: "o menu está com um design muito quadrado,
não tem textura, não tem definição, não tem contraste, não está da
forma que eu quero. Ele precisa seguir essa amostra de traços em
tudo: não só nos bonecos, não só no design dos personagens, mas
também dos menus, das telas de configuração, das telas de edição de
habilidade, da loja. Todo tipo de design que envolve o jogo precisa
passar por esse critério, ele tem que ser aprovado nesse critério."
Placeholder técnico NÃO é arte aprovada. A aprovação visual é do
autor, por captura — nenhuma tela deste prompt é "arte final" sem o
veredito dele.

Leia antes: referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md
§1 (2XKO/Arcane), §7 e §7.1 (critério visual de todas as superfícies)
e docs/pilares-design.md no repo Blvckbirdie/Symphony-of-Blood; e
andamento/validacao-prompt3-texto-ui.md (veredito técnico × visual).

Critério visual obrigatório (vale para TODA superfície do jogo):
- Mesma amostra de traços dos personagens: desenho gótico feito à
  mão, tinta forte Demon Slayer/dark cartoon, pintura estilizada e
  textura pictórica de 2XKO/Arcane sobre o gótico próprio — sem
  copiar identidade, personagem, figurino ou paleta-assinatura de LoL.
- Moldura desenhada à mão: ferro retorcido, pergaminho escuro,
  cantos e bordas irregulares pintados; proibido painel quadrado
  chapado, retângulo limpo de aplicativo e cor chapada sem textura.
- Textura visível em tamanho real: pincelada/grão pictórico no
  painel, no botão e no ícone; definição de contorno de nanquim,
  sem borrão de upscale nem brilho plástico/vetorial.
- Contraste: texto legível sobre qualquer fundo da tela, razão de
  contraste texto/fundo ≥ 4,5:1 medida e reportada por tela;
  contorno escuro em texto sobre o jogo; foco visível pela cor da
  aura do herói + mudança de forma/luz (nunca só cor).
- Estados distinguíveis: normal, foco, pressionado e desabilitado
  diferentes em luz/textura/forma, legíveis em 1920×1080 e em
  ~19,5:9 mobile, texto ≥ 20 px em 1080p, toque ≥ 64×64 px.

Escopo deste passe (arte sobre a base existente, mesmo atlas/quad):
a) Novo atlas de UI desenhado no traço do jogo substituindo o
placeholder atual (assets/ui/ui_atlas.png 256×128): painéis e
molduras 9-slice pintados, botões nos 4 estados, barras de
vida/aura/chefão com textura, ícones pintados de Slots 1–4, poção,
combo e toque (direcional, ataque, pulo, esquiva, slots, poção).
b) Aplicar em todas as telas existentes: menu principal, pausa,
opções/configuração, mapa/seleção, morte, vitória, caixa de
diálogo e HUD da fatia (retrato, vida, aura, combo 10/25/50/100,
Slots 1–4 com véu de recarga, barra do chefão 65%/35%, poções).
c) Estrutura visual (sem gameplay nem economia) das telas que ainda
não existem: edição de habilidade/preparação de slots e loja —
layout, molduras, ícones e estados no mesmo traço, strings só por
chave de localização (novas chaves no CSV, sem texto em imagem),
para o autor aprovar a linguagem visual antes da implementação.
d) Cor de destaque = aura do herói selecionado em foco, seleção e
detalhes; fundo de menu com pintura/atmosfera gótica (não chapado),
sem esconder texto nem competir com o foco.

Restrições técnicas (não regredir o Prompt 3): tudo pelo mesmo quad
texturizado do flipbook (uv_rect, vk_sprite25d, agrupamento por
atlas); proibido voltar ao overlay RGBA8 tela cheia em CPU (custo
de UI continua ~0,02 ms P50 e 0 B de upload tela cheia/frame, medido
antes/depois na mesma cena); localização por chave e pseudo-locale
intactos; navegação teclado/gamepad/toque, âncoras seguras ≥ 48 px,
toque ≥ 64 px configurável e persistido (Save v2) intactos; fonte
5×7 continua só em debug/editor; atlas ≤ 2048×2048.

Aceite (todos, com evidência): capturas headless ANTES/DEPOIS, na
mesma cena e resolução, de menu principal, pausa, opções, edição de
habilidade, loja (estrutura), diálogo, morte, vitória e HUD em
16:9 e ~19,5:9; contraste texto/fundo medido ≥ 4,5:1 por tela;
nenhum painel quadrado chapado sem textura nas capturas; estados de
botão distinguíveis nas capturas; pseudo-locale sem estourar layout
com a arte nova; custo de frame da UI medido sem upload tela cheia;
ctest SEM REGRESSÃO bloqueante: total ≥ 10.987 checks, 0 falhas
(8.858 umbra_tests + 2.129 umbra_descent_tests), com testes novos
para regiões/estados do atlas novo se o formato mudar.

Entregue: diff, capturas antes/depois lado a lado, tabela de
contraste por tela, saída do ctest (total antes/depois), custo de
UI antes/depois e lista do que continua placeholder. Não declare
arte aprovada: o veredito visual final é do autor sobre as capturas.
```

## Prompt 3.2 — HUD/controles da tela do jogo + seis propostas novas (estrutura visual e de dados)

- **Objetivo:** por determinação do autor (2026-12-25, 17:24 -03:
  "3.2 ele tem que ser para as seis novas propostas que nós colocamos
  aqui agora"), o 3.2 entrega, junto da correção do HUD/controles
  reprovados (textura/realismo tipo Shadow Hunter, centro livre,
  título da fase que desaparece, HP realista em moldura gótica com
  perfil escolhível, joystick analógico), a **estrutura visual e de
  dados** das seis propostas: (1) seleção de personagem com heróis
  bem característicos; (2) equipamentos em 6 peças com melhoria por
  matéria-prima; (3) moedas/lojas — ouro, matéria-prima e moeda da
  loja mística, sem pay-to-win; (4) PvP como estrutura visual;
  (5) runas/órbita nos três focos; (6) salas 3–4 contínuas com
  travessia por limiar/porta, GO e cinemática do chefão (estrutura
  visual + prova estrutural mínima; implementação completa nos
  Prompts 8/9). Menus e demais telas aprovados não são refeitos.
- **Entrada:** ficha técnica estética §7–§7.6;
  `docs/direcao-sistemas-telas-2026-12-25.md`; referências oficiais
  Shadow Hunter (TapTap 229743 e 240027) e vídeo de travessia
  (https://www.youtube.com/watch?v=LJub8o--5as), com tempero Demon
  Slayer e sem copiar arte/layout-assinatura.
- **Saída esperada:** HUD/controles corrigidos + telas/estruturas das
  seis propostas sobre a base técnica, esquemas de dados versionados
  com exemplos marcados [A DETALHAR], capturas antes/depois e das
  telas novas em 16:9 e ~19,5:9 para aprovação do autor.
- **Critérios de aceite:** nenhum ícone de habilidade no centro;
  nenhum controle de setas; joystick analógico testado; título da
  fase aparece e desaparece; seis propostas capturadas e navegáveis;
  nenhum valor inventado como cânone nem efeito em combate/economia;
  travessia sem loading/fade na prova estrutural ou fronteira
  explícita para os Prompts 8/9; contraste ≥ 4,5:1 por tela; custo de
  UI sem upload tela cheia; **aprovação visual final é do autor**.
- **Testes:** `ctest` sem regressão **≥ 10.987 checks**, 0 falhas.
- **Estado (2026-12-25):** executado e **validado tecnicamente com
  ressalvas** (PR #18 do umbra25d @ `f5e3dfc`, empilhada sobre a PR #17;
  ctest 17.359/17.359, 0 falhas; contraste 11,08:1–14,72:1; custo de UI
  0 B upload, P50 0,0146 ms). **Visual REPROVADO pelo autor em
  2026-12-25, 18:06 -03**, por distância da referência: o design e a
  animação têm que ser mais próximos dos links do Shadow Hunter que ele
  mostrou — está muito distante ainda. A estrutura técnica segue
  válida; **não mergear as PRs #17/#18 como arte aprovada**. A
  aproximação é o Prompt 3.3, construído sobre a base empilhada.
  Detalhe: `andamento/validacao-prompt3-2-hud-seis-propostas.md` e
  ficha estética §7.7.

```text
Blood Song — Marco 0, Prompt 3.2: passe de arte do HUD/controles da
tela do jogo E estrutura visual e de dados das seis propostas novas do
autor, sobre a base técnica dos Prompts 3 e 3.1 (Umbra25D,
Blvckbirdie/umbra25d). Não implemente gameplay completo, economia
completa nem PvP jogável; não refaça a base técnica, não altere
números de combate e NÃO refaça nem regrida as telas já aprovadas
pelo autor. As telas/sistemas novos entram como ESTRUTURA para
aprovação visual do autor por captura, com dados de exemplo marcados
como teste/[A DETALHAR] — nenhum nome, preço, valor ou regra fina
inventado aqui vira cânone.

Contexto e veredito que motiva este prompt: o autor avaliou as telas
do passe de arte de UI e aprovou menus e demais telas — nas palavras
dele, "as demais coisas ficaram perfeitas". A correção é SÓ a tela do
jogo, onde aparecem o HUD e os controles, que ele reprovou: "nessa
tela o design está muito ainda amador, tem que ter essa questão das
texturas, do realismo. Você pode seguir a tela de controle do próprio
Shadow Hunter. Essas habilidades que você colocou no meio aqui você
não precisa colocar. A fase ela pode aparecer no centro da tela no
início, aí ela desaparece depois do jogo. O sangue, HP, você pode
tirar um pouquinho ali, você pode colocar mais realista, algum tipo
de moldura gótica mostrando a imagem do jogador ali, que se ele
quiser escolher algum tipo de imagem para colocar no perfil. E o
controle de seta para você andar tem que ser como se fosse um
joystick, uma alavanca analógica. Tem que simular isso aí."
Placeholder técnico NÃO é arte aprovada. A aprovação visual é do
autor, por captura — nenhuma tela deste prompt é "arte final" sem o
veredito dele.

Determinação do autor (2026-12-25, 17:24 -03): "3.2 ele tem que ser
para as seis novas propostas que nós colocamos aqui agora." Ou seja,
este prompt deixa de ser só o HUD/controles e passa a entregar,
junto dele, as seis propostas colocadas na sequência de referências:
(1) seleção de personagem na régua da referência, personagens bem
característicos; (2) equipamentos em 6 peças com melhoria por
matéria-prima; (3) moedas e lojas — ouro, matéria-prima e moeda da
loja mística de artefatos, sem pay-to-win; (4) PvP como modo previsto
(estrutura visual); (5) runas/órbita nos três focos; (6) fases com
3–4 salas contínuas sem carregamento, travessia por limiar/porta,
indicador GO e cinemática de entrada do chefão. Escopo honesto de
Marco 0: estrutura visual e de dados das telas/sistemas novos para o
autor aprovar a linguagem antes da implementação completa; economia,
PvP e sistemas completos ficam para os marcos próprios, pós-portão.

Leia antes: referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md
§7 a §7.6 (critério visual, HUD/controles, referências oficiais,
sistemas/telas e travessia de salas) e
docs/direcao-sistemas-telas-2026-12-25.md no repo
Blvckbirdie/Symphony-of-Blood; e o critério visual geral: mesma
amostra de traços dos personagens — desenho gótico feito à mão, tinta
forte Demon Slayer/dark cartoon, pintura e textura pictórica de
2XKO/Arcane sobre o gótico próprio, sem copiar identidade, arte,
ícones ou layout-assinatura de Shadow Hunter ou de LoL. Shadow Hunter
é referência de LAYOUT e ACABAMENTO de HUD de ação mobile (onde cada
controle mora, tamanho, leitura em combate, textura/realismo dos
botões), nunca fonte de desenho para copiar.

Adendo de referência do autor (2026-12-25, 16:37 -03 — parte deste
prompt): as imagens e telas a seguir são as do Shadow Hunter: Lost
Worlds (https://www.taptap.io/br/app/229743), com influência de
animação Demon Slayer nos efeitos — ficha estética §7.3. Detalhes
concretos que refinam este HUD, sem mudar as cinco correções acima
nem o centro livre: joystick virtual CIRCULAR escuro translúcido no
canto inferior esquerdo; arco de botões CIRCULARES escuros
translúcidos com ícones dourados no inferior direito, ataque maior
que os demais (ícone próprio do Blood Song, sem copiar o desenho da
referência), pulo/esquiva/Slots 1–4/poção ao redor e contorno
luminoso marcando estado; retrato+nome+nível no canto superior
esquerdo com barra de vida e barra secundária fina (aura) na moldura
gótica; fase/cronômetro no topo central; pausa no canto superior
direito; combo grande em fonte serifada dourada SEM caixa atrás;
barras finas vermelhas sobre os inimigos comuns (a barra do chefão
continua inferior central, com nome e marcas 65%/35%). Paleta de
acabamento: preto/azul-petróleo/marrom/dourado envelhecido com
acentos saturados, no traço gótico à mão do Blood Song — referência
é régua de layout/acabamento, nunca arte para copiar.

Adendo da segunda referência do autor (2026-12-25, 17:03 -03 — parte
deste prompt): Shadow Hunter: Offline Premium
(https://www.taptap.io/br/app/240027), ficha estética §7.4. Refinos
de HUD que não contradizem as cinco correções nem o centro livre:
retrato CIRCULAR emoldurado com nome/nível, HP com número e ícones
de buff pintados junto ao HP; cronômetro/pausa/fase no superior
direito; combo grande amarelo no meio-direita sem caixa; indicador
vermelho de inimigo fora da tela na borda; dano flutuante com Crit
destacado; joystick circular translúcido grande com marcações e
botão central; arco com hierarquia por tamanho/cor — ataque bem
maior, habilidades menores, pulo/dash em posições fixas, suprema
(Slot 4) em cor própria brilhante (a cor da aura do herói), slot
bloqueado cinza com cadeado e poção/consumível com contador acima
do arco. A barra do chefão continua inferior central com nome e
marcas 65%/35% (a referência a põe larga no topo-centro; aproveita-se
largura/nome/leitura, não a posição). Ressalva: nenhuma captura da
referência mostra mapa de mundo/fases — a progressão dela é em
câmaras/estágios numerados; não invente mapa visual a partir dela.

Escopo A — tela do jogo (HUD + controles), as cinco correções do autor:
a) Textura e realismo no nível da tela de controle do Shadow Hunter:
   botões de ação, joystick, barras e molduras pintados com textura
   pictórica visível, volume/luz e contorno definido no traço do
   jogo; nada amador, quadrado ou chapado (§7.1 vale inteiro aqui).
b) NENHUMA habilidade no meio da tela: retirar ícones de habilidade/
   slots do centro; o centro fica livre para o combate. Slots 1–4 e
   poção moram no arco de botões à direita (no mobile os ícones SÃO
   os botões), como já especificado.
c) Nome/número da fase no centro no início: ao entrar na fase, o
   título da fase (string por chave de localização, fonte gótica de
   título, moldura pintada) aparece no centro da tela e desaparece
   sozinho quando o jogo começa (fade de saída; duração curta e
   configurável por dado, sem bloquear entrada nem combate). Depois
   disso, nada permanente no centro.
d) Sangue/HP mais realista e um pouco menor: barra de vida
   vermelho-sangue com textura/volume pintados, reduzida em relação
   à atual sem perder leitura, dentro de moldura gótica desenhada à
   mão junto à barra de aura na cor do herói e à imagem do
   jogador/herói emoldurada no canto superior esquerdo. A imagem do
   perfil é escolhível pelo jogador (retrato do herói selecionado
   como padrão; estrutura de dados/config para imagem de perfil
   escolhida, persistida no Save v2; sem upload de imagem neste
   prompt — só o encaixe, a moldura e a persistência da escolha
   entre retratos disponíveis).
e) Movimento por joystick/alavanca analógica simulada: substituir o
   controle de setas por joystick virtual à esquerda — base pintada
   + alavanca que acompanha o dedo dentro do raio, com retorno ao
   centro ao soltar, zona morta e magnitude analógica produzindo a
   ação semântica de movimento (direção e intensidade), no mesmo
   sistema de ações dos Prompts 3/3.1. Tamanho, opacidade e
   espelhamento para canhotos configuráveis e persistidos; área de
   toque maior que o desenho; só aparece com toque. No PC, teclado/
   gamepad continuam produzindo as mesmas ações e o joystick não
   aparece sem toque.

Escopo B — as seis propostas novas: estrutura visual e de dados para
aprovação do autor por captura. Todas no mesmo traço/critério §7.1,
com tempero Demon Slayer (aura em chamas na cor do herói, cortes em
fitas/arcos, sangue estilizado localizado, poses dramáticas), sem
copiar arte, ícones ou layout-assinatura das referências. Navegação
completa por teclado/gamepad/toque, texto só por chave de
localização, estados distinguíveis por luz/textura/forma (nunca só
cor) e dados de exemplo explicitamente marcados como teste. Onde o
design ainda não fechou (nomes/fontes/preços de moedas, atributos/
raridades/teto de melhoria, catálogo da loja mística, formato do
PvP, pontos/valores/respec de runas), entregue o ENCAIXE — esquema de
dados versionado, estados da tela e persistência da escolha — com
valores de exemplo zerados ou marcados [A DETALHAR], nunca como
cânone nem afetando números de combate/hits×HP:
1) Seleção de personagem: lista de retratos emoldurados dos 5 heróis
   (Alaric, Roderick, Morgana, Calenor, Borin), herói grande em
   destaque central em pose característica — silhueta, aura na cor
   do herói, arma e pose reconhecíveis de imediato —, atributos e
   ícones de habilidade ao lado a partir dos dados existentes
   (proposta calculada continua marcada como proposta), estado
   bloqueado × liberado e aura em chamas atrás do destaque. Não
   invente regra de desbloqueio: use o estado que os dados já
   registram. A escolha do herói persiste na estrutura de
   dados/config existente.
2) Equipamentos em 6 peças: herói cercado pelos slots capacete,
   armadura do tórax, botas, anéis, colares e espada/arma do herói;
   grade de itens em células emolduradas com raridade por
   luz/textura; equipar/desequipar como estado local da estrutura;
   ação de melhoria da peça com custo em matéria-prima exibido como
   dado de exemplo [A DETALHAR], sem aplicar atributo nem mudar
   número de combate. Esquema de dados do item (id, slot, raridade,
   nível de melhoria) versionado e validado por teste.
3) Moedas e lojas: barra superior com ouro, matéria-prima e moeda
   da loja mística (ícones pintados próprios + saldo de exemplo);
   loja mística como tela separada de artefatos — grade em molduras
   góticas, preço e saldo legíveis, estado comprável × sem saldo ×
   bloqueado. Sem transação real, sem fonte/preço de cânone e sem
   pay-to-win: é a estrutura visual e o esquema de carteira/saldos
   para o autor aprovar; economia completa é design pós-portão.
4) PvP (estrutura visual): tela de versus/arena com os dois heróis
   grandes separados, retratos em moldura com nome/nível/poder de
   exemplo, lista de oponentes e ranking como dados de teste, auras
   em chamas opostas na apresentação. Sem rede, sem pareamento, sem
   combate PvP e sem recompensa: formato/balanceamento são marco
   próprio pós-portão; aqui só a linguagem visual aprovável.
5) Runas/órbita nos três focos: órbita/árvore de nós pintados
   ligados por linhas de tinta, painel de detalhe do nó em foco e
   os três focos do autor — ATAQUE (escolher entre dano PvP, dano ao
   chefão ou ataque básico), DEFESA (defesa/resistência ou outro
   tipo de runa de defesa) e DROP (item drop rate ou sorte) — com
   foco total num dos três permitido e comunicado na tela.
   Selecionar foco/nó é estado local persistível da estrutura, sem
   aplicar valor: pontos/valores/respec são [A DETALHAR].
6) Salas contínuas e travessia (estrutura visual + prova estrutural
   mínima): estrutura visual do limiar (arco/vão de porta como
   moldura gótica desenhada à mão), do indicador "GO" com seta na
   borda ao liberar a sala e da cinemática de entrada do chefão
   (HUD some na apresentação e volta com a barra do chefão inferior
   central 65%/35%); esquema de dados da fase em 3–4 salas
   (grafo de salas, limiares, sala do chefão) e, onde a cena de
   teste existente permitir sem quebrar a sequência, prova
   estrutural mínima em headless: cruzar o limiar troca a sala ativa
   SEM loading nem fade, preservando HUD, cronômetro e momento
   (velocidade/direção) do personagem, e o GO some ao cruzar. A
   implementação completa da travessia — pré-carregamento da sala
   adjacente, costura de câmera/parallax, regra de sala limpa,
   retorno de sala, duração/skip da cinemática e as salas dentro da
   fatia 1–10 — pertence aos Prompts 8/9 (Marco 2) e NÃO é prometida
   aqui; registre no relatório exatamente onde essa fronteira ficou.
   Ressalva da referência: no vídeo não há porta física animada
   abrindo; a "porta" é limiar/moldura que se cruza sem parar.

Manter do HUD já aprovado/especificado: contador de combo pintado
(marcos 10/25/50/100, some após a janela de combo), barra do chefão
inferior central com nome e marcas de fase 65%/35%, indicador de
poções junto ao retrato, cor de destaque = aura do herói, âncoras
seguras ≥ 48 px, paisagem obrigatória no mobile, texto ≥ 20 px em
1080p. As demais telas aprovadas pelo autor (menus e restantes) NÃO
são refeitas nem regredidas neste prompt; as telas do Escopo B são
estruturas novas para aprovação, não redesenho do aprovado.

Restrições técnicas (não regredir os Prompts 3/3.1): tudo pelo mesmo
quad texturizado do flipbook (uv_rect, vk_sprite25d, agrupamento por
atlas); proibido voltar ao overlay RGBA8 tela cheia em CPU (custo de
UI continua ~0,02 ms P50 e 0 B de upload tela cheia/frame, medido
antes/depois na mesma cena); localização por chave e pseudo-locale
intactos — título da fase e qualquer texto novo só por chave, sem
texto em imagem — inclusive nas telas novas; navegação
teclado/gamepad/toque intacta em todas as telas; esquemas de dados
novos versionados e validados, escolhas persistidas sem quebrar o
Save v2 (migração testada se o formato mudar); dados de exemplo
marcados como teste/[A DETALHAR] no código, nos dados e no
relatório, sem afetar combate, economia ou progressão reais; toque
≥ 64×64 px configurável e persistido (Save v2); fonte 5×7 continua
só em debug/editor; atlas ≤ 2048×2048; contraste texto/fundo
≥ 4,5:1 medido e reportado.

Aceite (todos, com evidência): capturas headless ANTES/DEPOIS da tela
do jogo, na mesma cena e resolução, em 16:9 (1920×1080) e ~19,5:9,
mostrando: HUD completo em combate, joystick em repouso e acionado
(alavanca deslocada), título da fase no centro no início e a mesma
cena depois que ele desaparece, moldura gótica com imagem do jogador
e barra de HP reduzida e realista, combo serifado dourado sem caixa,
fase/cronômetro no topo central, pausa superior direita e barras
finas sobre inimigos; nenhum ícone de habilidade no centro em
nenhuma captura; nenhum controle de setas. Capturas das seis
propostas, nas mesmas resoluções: seleção de personagem (herói em
destaque com aura), equipamentos com os 6 slots e a melhoria,
barra de moedas e loja mística, versus/arena PvP, runas/órbita nos
três focos e a sequência de travessia (sala com GO na borda, limiar,
sala seguinte, cinemática do chefão sem HUD e luta com barra do
chefão). Contraste texto/fundo ≥ 4,5:1 medido e reportado por tela;
pseudo-locale sem estourar layout em nenhuma tela nova; custo de
frame da UI medido sem upload tela cheia; ctest SEM REGRESSÃO
bloqueante: total ≥ 10.987 checks, 0 falhas (8.858 umbra_tests +
2.129 umbra_descent_tests), com testes novos para o joystick
analógico (zona morta, magnitude, retorno ao centro, espelhamento),
para o título da fase (aparece no início, desaparece, não bloqueia
entrada), para a persistência da imagem de perfil e das escolhas
das estruturas novas (herói, equipamento, foco/nó de runa), para a
validação dos esquemas de dados novos (item, carteira, runas, grafo
de salas) e para a prova estrutural da travessia (cruzar o limiar
troca a sala sem loading/fade, preserva HUD/cronômetro/momento e
apaga o GO), se ela couber na cena de teste — se não couber, o
relatório diz isso explicitamente e a prova fica registrada para os
Prompts 8/9, sem fingir entrega.

Entregue: diff, capturas antes/depois lado a lado da tela do jogo e
capturas das seis propostas, tabela de contraste por tela, saída do
ctest (total antes/depois), custo de UI antes/depois, lista do que
continua placeholder/[A DETALHAR] (moedas, atributos, catálogo,
formato do PvP, valores de runas) e a fronteira exata da travessia
(o que a prova estrutural cobriu e o que fica para os Prompts 8/9).
Não declare arte aprovada nem sistema completo: o veredito visual
final é do autor sobre as capturas, e economia/PvP/sistemas
completos são marcos próprios pós-portão.
```

## Prompt 3.3 — Aproximação visual, de animação e de profundidade 3D/2.5D à referência (veredito do autor sobre o 3.2)

- **Objetivo:** fechar a distância que o autor reprovou em 2026-12-25,
  18:06 -03 ("o design e a animação têm que ser mais próximos daquilo
  que eu tinha mostrado nos links do Shadow Hunter; muito distante
  ainda") entre o HUD/controles e as seis telas novas do 3.2 e as
  referências oficiais (Lost Worlds, Offline Premium e vídeo de
  chefões) como régua de layout, acabamento, **animação e profundidade**
  — observação do autor em 2026-12-25, 18:08 -03: "não tem que estar
  estático igual está ali no exemplo que você deu no 3.2, ele tem que
  ser visto de forma 3D igual no Shadow Hunter" (ficha §7.8) — e determinação do autor em 2026-12-25, 18:58 -03: mandar o 3.3 com o design do repositório Symphony-of-Blood como fonte, com os personagens atuais só de teste (ficha §7.9) — com tempero
  Demon Slayer e sem copiar arte. Personagens grandes e característicos
  de TESTE, com retratos dedicados de teste dos 5 heróis no traço do
  repositório e anel do retrato vazado — nenhum personagem de teste é
  arte final nem cânone visual fechado;
  HUD/controles no acabamento da referência; cena vista de forma
  3D/2.5D — parallax real com câmera se movendo (primeiro plano/meio/
  fundo), chão com perspectiva, luz/sombra com volume, personagens com
  presença tridimensional na leitura (escala, sombra no chão,
  iluminação) sobre a Camera25D/pipeline 2.5D, sem prometer 3D
  poligonal completo fora do motor; arco gótico pintado com espessura
  e GO em chamas; animação (aura em
  chamas, cortes em fitas, dash com rastro, hit-stop/dano, transições,
  cinemática do chefão) provada em sequência de capturas ou GIF/vídeo
  curto, não só imagem parada.
- **Entrada:** design do repositório Blvckbirdie/Symphony-of-Blood
  como fonte — ficha técnica estética §7–§7.9, referências e dados
  registrados; `docs/direcao-sistemas-telas-2026-12-25.md` §10–§12;
  `andamento/validacao-prompt3-2-hud-seis-propostas.md` (placeholders
  declarados a eliminar); base empilhada PR #17 (3.1) + PR #18 (3.2) do
  umbra25d, sem mergear nenhuma como arte aprovada.
- **Saída esperada:** passe de arte/animação/profundidade sobre a
  estrutura do 3.2, capturas antes/depois lado a lado em 16:9 e
  ~19,5:9, prova animada (incluindo câmera/parallax em movimento,
  travessia com profundidade e cinemática do chefão com escala/
  profundidade), tabela de aproximação elemento a elemento com a
  linha "profundidade/3D", lista de personagens/retratos marcados
  como TESTE substituível e fronteira honesta do que não couber no
  Marco 0, incluindo a fronteira 3D/2.5D.
- **Critérios de aceite:** nenhum retrato reaproveitado de outro herói
  (fim do Alaric escurecido e do miolo opaco; retratos dedicados são
  de teste e marcados assim, nenhum personagem de teste apresentado
  como arte final), nenhum fundo chapado, nenhuma cena
  estática — profundidade provada em sequência animada; limiar como arco
  gótico pintado; centro livre e cinco correções do HUD intactos;
  menus aprovados no 3.1 sem regressão provada por captura; animação
  provada em sequência/GIF; contraste ≥ 4,5:1 por tela; custo de UI
  sem upload tela cheia; **aprovação visual final é do autor** — só
  depois dela as PRs #17/#18 mergeiam como base e a sequência segue ao
  Prompt 4.
- **Testes:** `ctest` sem regressão **≥ 17.359 checks**, 0 falhas (piso
  do 3.2, com PRs #17/#18 como base empilhada).
- **Estado (2026-12-25):** preparado após o veredito de reprovação
  visual do 3.2, alterado no mesmo dia com a observação de
  profundidade 3D/2.5D do autor (18:08 -03, ficha §7.8) e com a
  determinação de mandar o comando com o design do repositório e os
  personagens atuais só de teste (18:58 -03, ficha §7.9); pronto para
  o autor colar no Antigravity.

```text
Blood Song — Marco 0, Prompt 3.3: passe de APROXIMAÇÃO VISUAL, DE
ANIMAÇÃO E DE PROFUNDIDADE 3D/2.5D à referência, sobre a estrutura
técnica dos Prompts 3, 3.1 e 3.2 (Umbra25D, Blvckbirdie/umbra25d). Base de trabalho: as PRs #17
(3.1) e #18 (3.2) empilhadas — construa sobre a #18, sem mergear
nenhuma das duas como arte aprovada. Não implemente gameplay
completo, economia completa nem PvP jogável; não refaça a base
técnica, os esquemas de dados nem os números de combate do 3.2; e
NÃO refaça nem regrida os menus e demais telas que o autor aprovou
no 3.1 ("as demais coisas ficaram perfeitas"). O foco deste passe é
só o que o autor reprovou: o HUD/controles da tela do jogo e as seis
telas novas do 3.2 (seleção de personagem, equipamentos, moedas/
loja mística, PvP, runas/órbita e salas/travessia).

Veredito do autor que motiva este prompt (2026-12-25, 18:06 -03),
sobre as capturas do Prompt 3.2: o design e a animação têm que ser
mais próximos daquilo que ele mostrou nos links do Shadow Hunter;
está muito distante ainda. Ou seja: VISUAL REPROVADO por distância
da referência. A estrutura técnica do 3.2 segue válida e não se
joga fora; o que falta é aproximação de acabamento, presença e
animação. Placeholder técnico NÃO é arte aprovada, e imagem parada
sozinha não prova animação: a aprovação é do autor, por capturas em
sequência e prova animada curta.

Observação adicional do autor (2026-12-25, 18:08 -03), parte deste
prompt: "não tem que estar estático igual está ali no exemplo que
você deu no 3.2, ele tem que ser visto de forma 3D igual no Shadow
Hunter, entendeu? Essa é outra observação também a ser feita."
Ou seja: além de design e animação próximos da referência, a cena
tem que ser VISTA COM PROFUNDIDADE — apresentação 3D/2.5D, nada
estático nem chapado como nas capturas do 3.2. O Umbra25D nasceu
para isso (jogo 2D com visuais 3D): use a Camera25D e o pipeline
2.5D existentes para entregar profundidade real de leitura —
camadas em parallax com a câmera se movendo, primeiro plano, meio
e fundo, chão com perspectiva, luz e sombra dando volume e
personagens com presença tridimensional na leitura (escala, sombra
no chão, iluminação) mesmo com a arte 2D desenhada à mão. Não
prometa 3D poligonal completo se o motor não o entrega neste marco:
o requisito é a leitura de profundidade da referência; onde o
motor limitar, declare a fronteira no relatório em vez de fingir.

Determinação adicional do autor (2026-12-25, 18:58 -03), parte deste
prompt: mandar agora este comando 3.3 COM O DESIGN DO REPOSITÓRIO, e
os personagens desse repositório são SÓ DE TESTE. Ou seja: a fonte do
design é o repositório Blvckbirdie/Symphony-of-Blood — ficha estética
§7 a §7.9, documentos de direção, referências e dados registrados lá —
e não invenção solta nem cópia da referência externa. Os personagens
atuais (heróis, retratos e destaques usados nas telas e na cena de
prova) são TESTE/placeholder: servem para provar estrutura, presença,
animação e profundidade, NÃO são arte final nem cânone visual
fechado, e serão substituídos pela arte aprovada. Nenhum personagem
de teste vira arte aprovada por aparecer neste passe; retratos
dedicados pedidos abaixo são estrutura de teste no traço do
repositório, um por herói, para o autor julgar aproximação de
design, animação e profundidade — não o personagem final. No
relatório, liste cada personagem/retrato de teste usado e marque-o
explicitamente como TESTE, substituível pela arte aprovada.

Régua de aproximação (layout, acabamento E animação — nunca arte
para copiar): as três referências oficiais do autor — Shadow
Hunter: Lost Worlds (https://www.taptap.io/br/app/229743, ficha
§7.3), Shadow Hunter: Offline Premium
(https://www.taptap.io/br/app/240027, ficha §7.4) e o vídeo de
chefões (https://www.youtube.com/watch?v=LJub8o--5as, ficha §7.6) —
com o tempero Demon Slayer (aura em chamas na cor do herói, cortes
em fitas/arcos, sangue estilizado localizado, poses dramáticas) e o
critério §7.1–§7.9 inteiro: desenho gótico feito à mão, tinta forte,
textura pictórica visível em tamanho real, contorno de nanquim
definido, moldura desenhada à mão, contraste texto/fundo ≥ 4,5:1
medido e reportado por tela. Arte que "parecer Shadow Hunter"
(ícone, moldura, personagem ou composição reconhecível) reprova
como desvio de identidade, do mesmo modo que arte que "parecer
LoL". Aproximar é atingir o mesmo nível de presença, leitura,
volume, profundidade e energia — com desenho próprio.

Leia antes, no repo Blvckbirdie/Symphony-of-Blood — que é a FONTE do
design deste passe: referencias-design/ficha-tecnica/
FICHA-TECNICA-ESTETICA.md §7 a §7.9, docs/direcao-sistemas-telas-
2026-12-25.md, as referências e os dados registrados no repositório,
e o relatório/validação do Prompt 3.2
(andamento/validacao-prompt3-2-hud-seis-propostas.md), incluindo os
placeholders declarados que este passe elimina.

Escopo — atacar a distância de forma concreta e mensurável:

1) Personagens grandes e característicos (seleção, equipamentos,
   PvP): o herói em destaque ocupa a tela como na referência —
   corpo grande, silhueta legível de imediato, pose dramática, arma
   e aura em chamas na cor do herói atrás dele, respiro/idle sutil
   (capa/cabelo/aura em movimento), nunca boneco pequeno perdido em
   painel. Retratos DEDICADOS DE TESTE dos 5 heróis (Alaric,
   Roderick, Morgana, Calenor, Borin), no traço do repositório e
   marcados como TESTE substituível — estrutura para provar
   presença/animação/profundidade, não arte final nem cânone visual
   fechado —, cada um reconhecível pela silhueta,
   aura, arma e pose — fim do retrato do Alaric escurecido como
   placeholder de Morgana/Calenor/Borin; bloqueado se comunica por
   luz/textura/cadeado sobre o retrato próprio, nunca trocando o
   personagem. No HUD, o retrato circular (também de teste) ganha
   ANEL VAZADO: a imagem do jogador aparece dentro do anel, sem miolo opaco
   cobrindo o rosto. Na seleção, trocar de herói anima a transição
   (aura acende na cor nova, destaque entra com movimento), não é
   troca seca de sprite. Nas telas de seleção, equipamentos e PvP o
   herói grande tem PROFUNDIDADE: fundo em camadas (primeiro plano,
   meio e fundo em planos distintos), aura e partículas em planos
   separados do corpo, sombra no chão e leve movimento de
   câmera/respiro deslocando os planos entre si — nunca boneco
   colado em painel estático.

2) HUD/controles no acabamento da referência: botões CIRCULARES
   escuros translúcidos com volume/luz pintados e ícones dourados
   próprios, hierarquia clara por tamanho/cor (ataque bem maior que
   habilidades; pulo/dash em posições fixas e distintas; suprema/
   Slot 4 em cor própria brilhante = aura do herói em chamas; slot
   bloqueado cinza com cadeado; poção/consumível com contador acima
   do arco); joystick circular translúcido grande com marcações e
   botão central, alavanca com volume acompanhando o dedo e
   retornando ao centro com movimento; retrato circular emoldurado
   + nome/nível + HP com número e ícones de buff pintados; combo
   GRANDE sem caixa, crescendo/pulsando nos marcos; dano flutuante
   com Crit destacado subindo e sumindo; indicador vermelho de
   inimigo fora da tela na borda, pulsando na direção da ameaça;
   barras finas sobre inimigos; barra do chefão inferior central
   com nome e marcas 65%/35%. Centro livre, nenhuma habilidade no
   meio, nenhum controle de setas — as cinco correções do autor
   continuam valendo inteiras. O HUD e os controles continuam
   legíveis SOBRE a cena com profundidade: translucidez e contraste
   medidos contra o fundo em movimento, sem o cenário roubar a
   leitura dos botões nem os botões taparem o centro livre.

3) Cena vista de forma 3D/2.5D — nada estático, nada chapado
   (observação do autor, 18:08 -03): a cena de jogo e as telas novas
   são apresentadas com PROFUNDIDADE, como na referência. Fundo
   pintado em camadas com parallax REAL — primeiro plano, plano de
   jogo/meio e fundo se deslocando em velocidades distintas com a
   câmera se movendo (Camera25D), não camadas coladas numa imagem
   única; chão com perspectiva e leitura de piso onde o personagem
   pisa; silhueta escura e luz forte de fundo contextualizada com a
   fase (catedral/floresta do Estágio 1 na cena de prova), névoa e
   partículas em planos distintos e textura viva — fim do fundo
   chapado de painel atrás das telas novas e do HUD. Personagens
   com presença tridimensional na leitura mesmo com arte 2D à mão:
   escala coerente com o plano, sombra projetada no chão que
   acompanha pulo/dash, iluminação e luz de recorte separando o
   corpo do fundo, chefão enorme ganhando escala e profundidade na
   arena. O limiar entre salas vira ARCO GÓTICO PINTADO desenhado à
   mão (ferro retorcido/pedra com textura, luz vazando pela
   abertura) com espessura e planos — primeiro plano do arco
   passando à frente da câmera na travessia — fim da coluna
   geométrica placeholder. O indicador GO em chamas na borda
   pulsa/aponta com movimento e some ao cruzar o limiar. Fronteira
   honesta: profundidade de leitura 2.5D sobre o pipeline existente
   (Camera25D, flipbook, quad texturizado); se algum elemento da
   referência exigir 3D poligonal que o motor não entrega neste
   marco, declare no relatório o que foi aproximado por camadas/
   luz/escala e o que fica para marco próprio — sem fingir 3D
   completo nem entregar cena estática disfarçada.

4) Animação como critério de aceite, não enfeite: aura pulsando em
   chamas ondulantes (forma de chama, não só contorno aceso);
   cortes em fitas/arcos translúcidos seguindo a trajetória da arma
   com rastros e partículas; dash com rastro; hit-stop e números de
   dano no impacto; sangue estilizado localizado onde o golpe
   acerta; transições de tela com movimento (entrada/saída dos
   painéis, troca de herói, abertura da loja/runas); cinemática de
   entrada do chefão com movimento (HUD some, chefão enorme entra
   do lado oposto com apresentação, HUD volta com a barra do
   chefão); e a CÂMERA em movimento como parte da animação —
   parallax deslocando os planos, leve respiro/deriva nas telas de
   herói, travessia de salas com o primeiro plano passando e a
   cinemática do chefão com escala/profundidade (chefão enorme
   entrando em plano próprio contra o fundo). Tempos e curvas como
   dado editável, sem quebrar a janela de combo de 1,6 s nem os números de combate. Se algum
   elemento de animação da referência não couber no Marco 0 (por
   exemplo, folha completa de movimentos do herói em combate, que
   é dos marcos de gameplay), declare a fronteira no relatório em
   vez de fingir aproximação — o que este passe prova é a animação
   de HUD, telas, efeitos e apresentação.

Restrições técnicas (não regredir 3/3.1/3.2): tudo pelo mesmo quad
texturizado do flipbook (uv_rect, vk_sprite25d, agrupamento por
atlas); proibido voltar ao overlay RGBA8 tela cheia em CPU (0 B de
upload tela cheia/frame e custo de UI medido antes/depois na mesma
cena); localização por chave e pseudo-locale intactos, sem texto em
imagem, inclusive nas telas refeitas; navegação
teclado/gamepad/toque intacta; esquemas de dados e Save v2 do 3.2
preservados (exemplos [A DETALHAR] continuam marcados e sem efeito
em combate/economia); toque ≥ 64×64 px configurável e persistido;
atlas ≤ 2048×2048; âncoras seguras ≥ 48 px; paisagem obrigatória no
mobile; texto ≥ 20 px em 1080p; contraste ≥ 4,5:1 medido e
reportado por tela. A profundidade não pode quebrar o orçamento:
custo das camadas/parallax/partículas medido antes/depois na mesma
cena e declarado; se estourar, reduza camada/partícula antes de
achatar a cena. Menus aprovados no 3.1: captura de regressão
antes/depois provando que não mudaram.

Aceite (todos, com evidência):
- Capturas ANTES (3.2) × DEPOIS (3.3) lado a lado, mesma cena e
  resolução, em 16:9 (1920×1080) e ~19,5:9: HUD em combate com
  joystick em repouso e acionado, título da fase no centro e depois
  dele, retrato com anel vazado, combo grande sem caixa, dano
  flutuante com Crit, indicador de inimigo fora da tela; seleção de
  personagem com os 5 retratos dedicados DE TESTE (marcados como
  teste, substituíveis) e herói grande em destaque;
  equipamentos com os 6 slots; barra de moedas e loja mística;
  versus PvP com os dois heróis grandes; runas/órbita nos três
  focos com conectores desenhados; sequência de travessia (sala com
  GO em chamas, arco gótico pintado com espessura/planos, sala
  seguinte, cinemática do chefão sem HUD com escala/profundidade,
  luta com barra do chefão); e capturas da cena em dois pontos de
  câmera distintos provando os planos (primeiro plano/meio/fundo,
  chão com perspectiva, sombra do personagem no chão). Nenhum ícone
  de habilidade no centro; nenhum controle de setas; nenhum retrato
  placeholder; nenhum fundo chapado; nenhuma cena estática.
- PROVA DE ANIMAÇÃO E PROFUNDIDADE: para cada item animado (aura em
  chamas, corte em fita, dash com rastro, hit-stop + dano, combo
  pulsando, indicador de borda, GO, troca de herói, transições de
  tela, cinemática do chefão) E para a profundidade (câmera/
  parallax em movimento deslocando primeiro plano/meio/fundo,
  respiro de câmera nas telas de herói, travessia de salas com o
  primeiro plano do arco passando, cinemática do chefão com
  escala/profundidade, sombra do personagem acompanhando pulo/
  dash), sequência de capturas numerada quadro a
  quadro OU GIF/vídeo curto gerado do headless, com duração e
  quadros declarados — imagem parada não conta como prova de
  animação. Se a ferramenta de captura animada não existir ainda,
  entregue as sequências quadro a quadro e declare a fronteira.
- Tabela de aproximação: para cada elemento, o que a referência
  mostra (descrito, sem copiar arte), como estava no 3.2 e como
  ficou no 3.3 — incluindo a linha "profundidade/3D" (cena estática
  do 3.2 × apresentação 2.5D com parallax/câmera/planos do 3.3) —
  para o autor julgar a distância restante.
- Contraste ≥ 4,5:1 por tela; pseudo-locale sem estourar layout nas
  telas refeitas; custo de UI antes/depois sem upload tela cheia;
  ctest SEM REGRESSÃO bloqueante: total ≥ 17.359 checks, 0 falhas
  (15.230 umbra_tests + 2.129 umbra_descent_tests, piso do 3.2 com
  as PRs #17/#18 como base empilhada), com testes novos para o que
  nascer neste passe (anel vazado, retratos dedicados de teste por herói,
  estados animados/tempos como dado, fatores de parallax/ordenação
  de planos e sombra no chão como dado, prova de que menus
  aprovados não regrediram).

Entregue: diff, capturas antes/depois lado a lado, sequências/GIFs
de prova de animação, tabela de aproximação, tabela de contraste
por tela, saída do ctest (total antes/depois), custo de UI
antes/depois, lista de cada personagem/retrato usado marcado como
TESTE substituível pela arte aprovada, e lista honesta do que
continua placeholder/[A DETALHAR] ou fora do Marco 0, com a
fronteira declarada — incluindo
a fronteira 3D/2.5D: o que a profundidade entregou por camadas,
câmera, luz e escala, e o que exigiria 3D poligonal fora deste
marco. Não declare arte aprovada, personagem final nem sistema
completo: quem diz se aproximou o bastante da referência — em
design, animação e profundidade, não sobre personagem final — é o
autor, sobre as capturas e a prova animada; as
PRs #17/#18 só mergeiam como base depois desse veredito, e economia/
PvP/sistemas completos seguem marcos próprios pós-portão.
```

## Prompt 4 — Spike Android+iOS + verificação de PC jogável — caminho crítico

- **Objetivo:** provar ou refutar, em hardware real e com critérios
  escritos antes, que o Umbra25D roda um recorte mínimo no Android e
  no iOS **e** que a build de PC é jogável como produto (janela/tela
  cheia, teclado/gamepad remapeáveis, save, 60 fps) — antes de
  investir na fatia vertical. PC verde não valida mobile, e vice-versa.
- **Entrada:** `docs/umbra25d/especificacoes-motor/03-spike-mobile-android.md`
  (inteiro); recorte mínimo dos Prompts 2–3 (personagem flipbook + HUD
  com texto); **aparelho de referência nomeado pelo autor (P-A1 —
  hoje pendente)**.
- **Saída esperada:** APK debug reproduzível do recorte, caminho iOS
  confirmado com evidência, build de PC jogável verificada + relatório
  de decisão com números e pisos recomendados (aparelhos e PC);
  costuras de plataforma permanentes.
- **Critérios de aceite:** §4 da especificação, sem mover a trave —
  sucesso = todos (instala/abre em paisagem com build reproduzível;
  **60 fps sustentados por 10 min**, P95 ≤ 16,7 ms; **3 toques
  simultâneos** sem perder ação, poção pelo botão próprio, gamepad
  Bluetooth produzindo ações; flipbook 6 vértices/sprite e texto
  acentuado legível; áudio sem cortes; **suspender/retomar 10×** sem
  crash/tela preta/perda de save; save persiste; **PC jogável**:
  janela/tela cheia, teclado e gamepad remapeáveis, alt-tab sem perda
  de save, 60 fps no PC de referência; relatório entregue).
  Fracasso de qualquer item mata a hipótese, não o projeto: reportar
  para decisão do autor antes da fatia.
- **Testes:** roteiro repetível do recorte item a item; novos testes no
  `ctest` (mapeamento toque→ações, ciclo de vida, persistência em
  diretório injetado); **`ctest` sem regressão no desktop ≥ 10.097
  checks**, 0 falhas; medições sempre com aparelho/resolução/qualidade
  nomeados.
- **Pendência ligada:** P-A1 (aparelhos Android+iOS/piso gráfico). Sem
  aparelho real, só o bootstrap e parar.

```text
Blood Song — Marco 0, Prompt 4: spike Android+iOS + PC jogável do motor
Umbra25D (Blvckbirdie/umbra25d). Spike é experimento com prazo
fechado e critérios escritos antes: provar ou refutar que um recorte
mínimo roda no Android e no iOS e que o PC é jogável como produto. Não implemente gameplay, fases nem loja. iOS entra no spike: confirme o backend gráfico iOS (Metal ou camada de tradução) com evidência, sem inventar capacidade do motor. PC entra como plataforma jogável (decisão final do autor 2026-12-24): verifique build de PC fora do ambiente de desenvolvimento, janela redimensionável + tela cheia, teclado e gamepad remapeáveis produzindo as ações semânticas, alt-tab/minimizar sem perder save e 60 fps no PC de referência — sem usar o resultado do PC para declarar o mobile aprovado.

Leia e siga docs/umbra25d/especificacoes-motor/03-spike-mobile-
android.md no repo Blvckbirdie/Symphony-of-Blood — especificação
completa, incluindo os critérios da seção 4, que NÃO podem ser
alterados depois de medir.

PRÉ-CONDIÇÃO: aparelho de referência nomeado pelo autor (modelo,
Android, GPU, versão de Vulkan reportada) — hoje PENDENTE. Sem
aparelho real, faça só a confirmação do bootstrap (relatório do
Prompt 1, item mobile) e pare reportando a pendência. Emulador não
valida GPU/térmica/toque. Pré-condição técnica: o recorte usa
flipbook texturizado (6 vértices/sprite, Prompt 2) e UI em quads
(Prompt 3) — spike sobre sprite texel-a-texel ou overlay tela cheia
em CPU mede o gargalo errado.

Experimento (menor extensão que sobrevive): preset/toolchain NDK
gerando APK debug instalável a partir do mesmo C++; Activity
(GameActivity ou NativeActivity — decida e registre o porquê) com
superfície Vulkan, paisagem forçada, ciclo de vida completo
(suspender/retomar/perda de superfície/foco/área segura), diretórios
de dados/assets; costura de plataforma com esses eventos também
exercitada no desktop; entrada semântica única (mover, pular, atacar,
esquivar, slots 1–4, POÇÃO em ação própria, pausa,
confirmar/cancelar) produzida por toque multitouch com rastreio por
dedo sobre botões virtuais configuráveis ≥64 px, por gamepad
Bluetooth e por teclado/gamepad no desktop — gameplay nunca lê
dedo/tecla/GLFW direto; AAudio atrás de AudioDevice (SFX + loop de
BGM, interrupção sem crash); save no diretório do app persistindo
após fechar/reabrir; níveis de qualidade declarados (resolução
interna, passes/bloom, partículas, overlay) com o nível nomeado em
cada medição. Recorte: fundo/plataformas + um personagem flipbook
texturizado com física 120 Hz + HUD mínimo com texto pt-BR
acentuado. Se o aparelho não tiver Vulkan 1.3 + Dynamic Rendering +
Sync2, registre o fato e estime o custo das alternativas (piso alto
× caminho Vulkan 1.1/1.0 × GLES) — NÃO improvise um segundo RHI sem
decisão do autor.

Critérios (escritos antes, não mover a trave): SUCESSO = todos:
instala e abre em paisagem com build reproduzível por outra pessoa
seguindo o relatório; 60 fps sustentados por 10 min (P95 de frame
≤16,7 ms) na resolução/qualidade declaradas; 3 toques simultâneos
sem perder ação, poção pelo botão próprio, gamepad Bluetooth
produzindo ações; flipbook com vértices constantes e texto acentuado
legível; áudio sem cortes e interrupção sem crash;
suspender/retomar 10× sem crash/tela preta/perda de save; save
persiste após fechar/reabrir; relatório com números entregue.
FRACASSO = qualquer um: aparelho sem o Vulkan exigido e sem piso
aceitável; frame/térmica inviabilizam 60 fps no recorte mínimo mesmo
em qualidade baixa; ciclo de vida instável; build não reproduzível.
Fracasso mata a hipótese, não o projeto — reporte para decisão do
autor antes da fatia vertical.

Medição e testes: frame time P50/P95/P99, draws/vértices, memória,
10 min contínuos (temperatura/bateria), tempos de abertura e retorno
do suspend, vídeo curto do recorte — sempre com aparelho, resolução
e nível de qualidade nomeados. Roteiro repetível do recorte
(instalar → jogar → 3 toques → poção → gamepad → suspender/retomar
10× → save/reabrir) com resultado item a item. Testes novos no ctest
para mapeamento toque→ações, eventos de ciclo de vida e persistência
em diretório injetado. ctest SEM REGRESSÃO no desktop ao final: total
≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas.

Entregue: relatório de decisão (o que funcionou/quebrou nas três
plataformas, números, pisos recomendados de aparelho e de PC, custo
estimado do port completo, recomendação seguir/ajustar piso/repensar
render), roteiro repetível, saída do ctest antes/depois. Não altere
cânone, não prometa iOS além da evidência, não escale para fases
antes da decisão do autor.
```

---

# Marco 1 — Combate jogável (Alaric)

Pré-condição: Marco 0 aceito (flipbook + texto/UI; spike julgado ou
pendência P-A1 registrada; PC jogável verificado no Prompt 4 não
substitui o spike mobile).
Números-base abaixo são os de partida para playtest
(`docs/retomada-2026-12-24/04-level-qa.md` §b.4 + cálculo hits×HP);
**a fonte executável é o CSV→JSON** — se CSV e este pacote divergirem,
reportar a divergência, não escolher um lado em silêncio.

## Prompt 5 — Alaric jogável: movimento e combate direcional

- **Objetivo:** Alaric se movendo e lutando no Umbra25D com flipbook e
  dados CSV→JSON, numa arena de teste.
- **Entrada:** `dados/herois.csv`, `dados/ataques.csv`,
  `dados/inimigos.csv` + JSON gerado por `ferramentas/csv_para_umbra.py`;
  retomada 04 §b.2/b.4 (comportamento dos lacaios, números-base);
  `docs/propostas/calculo-hits-hp.md` (combo 1,6 s, multi-tick,
  hitstop); ficha técnica estética; assets/placeholder do Alaric e do
  Galho-Vivo/Cascudo no formato flipbook.
- **Saída esperada:** arena de teste jogável (desktop; toque se o spike
  já provou) com Alaric completo no básico + Galho-Vivo e Cascudo
  Apodrecido como bonecos de combate; telemetria local mínima.
- **Critérios de aceite verificáveis:**
  - Movimento Castlevania pelos números do dado (partida: HP 100,
    corrida 5,2 m/s, pulo 2,4 m com ápice 0,38 s, esquiva 3,2 m/0,28 s
    com 0,22 s de invulnerabilidade e cooldown 0,65 s); gravidade
    assimétrica, coyote time e buffer de entrada como dado editável.
  - Direcional completo: neutro N-N-N (8/8/12), cima lançador (10,
    lança e permite acertar no ar), frente investida (12, fecha
    distância), baixo esmagamento (18); janelas `hit_on`/`hit_off`
    vindas dos eventos do sidecar flipbook, não de constantes.
  - Janela de combo fixa de **1,6 s**; dano recebido reduz a janela
    restante pela metade, não zera; contador e marcos 10/25/50/100 no
    HUD; **sem decay/anti-spam** (rejeitado pelo cálculo).
  - Dano localizado legível: evento de dano com região/força/ângulo/
    ponto (Prompt 2), efeito de impacto no ponto, números agregados
    por swing; grau de sangue = escala S0–S4 decidida em docs/decisoes-2026-12-24/grau-de-sangue.md.
  - Galho-Vivo e Cascudo com o comportamento corrigido da retomada 04
    §b.2 (não só renomeados), telegrafia ≥ 0,45 s (pesado ≥ 0,75 s),
    nenhum número de gameplay hardcoded — tudo do JSON gerado.
  - 60 fps na arena; nenhum clip órfão de controle.
- **Testes:** testes novos no `ctest` para direcional/combo/dano a
  partir de dados de fixture; **`ctest` sem regressão ≥ 10.097 checks**,
  0 falhas; validador de dados exit 0; smoke headless.

```text
Blood Song — Marco 1, Prompt 5: Alaric jogável (movimento + combate
direcional) no motor Umbra25D. Só arena de teste; nenhuma fase ainda.

Pré-condições: flipbook 2D (Prompt 2) e texto/UI pt-BR (Prompt 3)
aceitos. Cânone: fatia vertical fases 1–10 só com Alaric von Kreiger
(aura vermelha, espada longa e fina); os outros 4 heróis NÃO são
jogáveis nesta etapa e nenhum número deles deve ser inventado.
16 chefões, não 8. Não invente história/personagens/golpes. Não
troque de motor. games/umbra_descent/ é demonstração do motor, não
base do jogo.

Entrada (repo Blvckbirdie/Symphony-of-Blood): dados/herois.csv,
dados/ataques.csv, dados/inimigos.csv e o JSON gerado por
ferramentas/csv_para_umbra.py; docs/retomada-2026-12-24/04-level-
qa.md seções b.2 (comportamento corrigido dos lacaios) e b.4
(números-base); docs/propostas/calculo-hits-hp.md (combo, multi-tick,
hitstop); referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md.
REGRA: número de gameplay vem do CSV→JSON, nunca hardcoded. Se o CSV
divergir dos números de partida abaixo, reporte a divergência e pare
— não escolha um lado em silêncio.

Atenção do bootstrap: no demo atual o ECS é decorativo
(apps/game/main.cpp cria entidades sem emplace de componentes
reais). Nesta arena, Alaric e bonecos são entidades ECS de verdade,
com componentes emplaced e sistemas rodando sobre eles — nada de
entidade vazia com lógica fora do ECS.

Implemente numa arena de teste:
1) Movimento do Alaric pelos números do dado (partida: HP 100,
corrida 5,2 m/s, pulo 2,4 m/ápice 0,38 s, esquiva 3,2 m em 0,28 s com
0,22 s de invulnerabilidade e cooldown 0,65 s), gravidade assimétrica
estilo Castlevania, coyote time e buffer de entrada como dado
editável, animação flipbook casada ao controle (1 clip por
movimento, eventos do sidecar mandam nas janelas).
2) Combate direcional: neutro = 3 cortes N-N-N (dano 8/8/12), cima =
lançador (10, lança o inimigo e permite continuar acertando no ar),
frente = investida (12, fecha distância), baixo = esmagamento (18).
Janelas ativas hit_on/hit_off vêm dos eventos do sidecar. Hitstop
como dado (proposta: 35/60/90 ms nos golpes básicos/direcionais).
3) Combo: janela fixa de 1,6 s (dano recebido reduz a janela restante
pela metade, não zera); contador no HUD com marcos 10/25/50/100;
PROIBIDO decay/anti-spam de janela (rejeitado pelo cálculo
hits×HP). Combo conta por inimigo atingido.
4) Dano localizado legível: usar o mecanismo do Prompt 2 (região,
força, ângulo, ponto de impacto), efeito de impacto no ponto,
números de dano agregados por swing. Grau de sangue já decidido (escala S0–S4,
docs/decisoes-2026-12-24/grau-de-sangue.md): efeito de impacto
compatível, nenhuma arte de ferida em escala nesta etapa.
5) Dois bonecos de combate com comportamento corrigido (retomada 04
b.2), números do dado: Galho-Vivo (HP 32; golpe de ramo 8, investida
10 telegrafada; cooldown 1,4 s) e Cascudo Apodrecido (HP 110;
pancada de casca 16, onda de impacto 12; cooldown 2,8 s; guarda
aberta 1,5 s após a pancada; não é lançado). Telegrafia visual +
sonora ≥0,45 s (pesado ≥0,75 s); inimigo não ataca fora de tela.
6) Telemetria local mínima (sem dado pessoal, sem conta): ataques por
tipo com acerto/erro, combo encerrado (maior/motivo), dano dado e
recebido por fonte, fps médio/mínimo. Saída em arquivo local.

Aceite (com evidência): arena jogável a 60 fps no desktop; os 4
direcionais executam e acertam conforme o dado, incluindo lançar e
acertar no ar; combo atravessa N-N-N + direcional dentro de 1,6 s e
quebra por decisão/erro legível, nunca "sozinho"; trocar um número no
CSV, regenerar o JSON e reiniciar muda o comportamento sem recompilar
gameplay (prova de que nada está hardcoded); nenhum clip sem
control; telegrafias nos tempos declarados.

Testes: novos no ctest para direcional, janela de combo e dano a
partir de fixture de dados. ctest SEM REGRESSÃO bloqueante: total
≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas. Validador de dados
(ferramentas/validar_pacote.py dados) exit 0. Smoke headless.

Entregue: build da arena + como rodar, diff, saída do ctest
(antes/depois), arquivo de telemetria de uma sessão de teste,
divergências dado×pacote encontradas e lista do fora de escopo.
Slots/Ultimate/poção são o próximo prompt — não antecipe.
```

## Prompt 6 — Slots 1–3 customizáveis, Ultimate, poção e HUD completo

- **Objetivo:** fechar o kit do Alaric e o HUD da fatia sobre os
  sistemas dos Prompts 2–3.
- **Entrada:** `dados/ataques.csv` (Slots, custos, `hits_contados`,
  `hitstop_ms`), `dados/herois.csv` (aura, poção 35%),
  `dados/progressao.csv`; cálculo hits×HP §7; retomada 04 §b.3
  (desbloqueios nas fases 5–8 como referência de ordem de ensino).
- **Saída esperada:** arena do Prompt 5 com kit completo, tela de
  preparação de slots (customização), HUD final da fatia e save de
  configuração/progresso mínimo.
- **Critérios de aceite verificáveis:**
  - Slot 1 Corte Giratório (16, cd 6 s, conta 4 hits), Slot 2
    Investida Aprimorada (20, cd 8 s, conta 2), Slot 3 Projétil
    Vermelho (22, cd 10 s + 15 de aura) — valores do dado; Slots 1–3
    **customizáveis** na tela de preparação (trocar golpe de slot
    persiste no save e muda o HUD); Ultimate no Slot 4 (60, barra de
    aura cheia 100, conta 8 hits, hitstop 140 ms proposto), nunca
    obrigatório para vencer a arena.
  - Aura 0–100 pelos ganhos do dado (+3 básico, +4 direcional, +4 ao
    derrotar lacaio comum, +8 Cascudo/Espírito, +2 ao receber dano;
    volta a 50 ao morrer — valores de partida, conferir no CSV).
  - **Poção em ação própria** (tecla, gamepad e botão de toque
    dedicados): +35% do HP máximo em 0,7 s, contagem no HUD, sem abrir
    menu; usar poção sob pressão é escolha real (não pausa o jogo).
  - HUD da fatia completo e legível em 16:9 e ~19,5:9: retrato, vida,
    aura, combo/marcos, Slots 1–4 com véu de recarga e custo, poções,
    barra de chefão (nome + marcas 65%/35%) demonstrável na arena.
  - Save versionado com CRC32 persiste configuração (idioma, botões de
    toque, remapeamento), slots customizados e progresso mínimo;
    fechar/reabrir restaura.
  - Slow-mo apenas como proposta calibrável em dado (gatilho/duração/
    fator), sem pausar o timer do combo (P-A8).
- **Testes:** novos no `ctest` (cooldown/custo de aura, contagem
  multi-tick, poção, persistência de slots/config); **`ctest` sem
  regressão ≥ 10.097 checks**, 0 falhas; validador exit 0.

```text
Blood Song — Marco 1, Prompt 6: kit completo do Alaric (Slots 1–3
customizáveis + Ultimate + poção) e HUD da fatia, sobre a arena do
Prompt 5. Nenhuma fase ainda.

Cânone: Slots 1–3 customizáveis + Slot 4 Ultimate (barra de aura
cheia); poção em AÇÃO PRÓPRIA (botão/tecla dedicados, nunca menu),
poção menor = +35% do HP máximo; janela de combo fixa de 1,6 s sem
decay. Só Alaric jogável; heróis 2–5 sem números inventados. Não
invente golpes: o kit é o dos dados. Não troque de motor.

Entrada (Blvckbirdie/Symphony-of-Blood): dados/ataques.csv (dano,
cooldown, custo de aura, hits_contados, hitstop_ms), dados/
herois.csv (aura, pocao_cura_menor_pct=0.35), dados/progressao.csv e
o JSON gerado; docs/propostas/calculo-hits-hp.md seção 7 (Slots,
Ultimate e aura na conta); docs/retomada-2026-12-24/04-level-qa.md
b.3/b.4. Número de gameplay vem do CSV→JSON, nunca hardcoded;
divergência dado×pacote é reportada, não resolvida em silêncio.

Implemente:
1) Slot 1 Corte Giratório (partida: 16 de dano, cooldown 6 s, conta
4 hits no combo), Slot 2 Investida Aprimorada (20, cd 8 s, conta 2),
Slot 3 Projétil Vermelho (22, cd 10 s + 15 de aura). Multi-tick é
contagem de combo, não dano inflado: números de dano na tela
agregados por swing. Hitstop como dado (proposta: 90 ms nos Slots).
2) Ultimate no Slot 4: 60 de dano com barra de aura cheia (100),
conta 8 hits, alimenta o combo em vez de interrompê-lo. Aura 0–100
pelos ganhos do dado (partida: +3 golpe básico, +4 direcional, +4 ao
derrotar lacaio comum, +8 Cascudo/Espírito, +2 ao receber dano,
volta a 50 ao morrer).
3) Customização: tela de preparação de slots (UI do Prompt 3, strings
por chave pt-BR) onde o jogador troca os golpes dos Slots 1–3 entre
os golpes desbloqueados do dado; a escolha persiste no save e o HUD
reflete ícones/custos/recarga. Sem golpes novos inventados: se só
houver um golpe por slot nos dados, a tela funciona com o que existe
e o relatório registra isso.
4) Poção em ação própria: tecla, gamepad e botão de toque dedicados
(≥64 px, fora do arco de slots), cura +35% do HP máximo em 0,7 s sem
pausar o jogo, contagem de poções no HUD, sem poção = ação sem
efeito com feedback legível (nunca abrir menu).
5) HUD da fatia completo sobre o sistema do Prompt 3: retrato, vida,
barra de aura, combo com marcos 10/25/50/100, Slots 1–4 com véu de
recarga e custo de aura, poções, e barra de chefão com nome e marcas
de fase 65%/35% (demonstrável na arena com o Cascudo ou boneco de
teste). Legível em 16:9 e ~19,5:9, âncoras seguras, texto ≥20 px em
1080p, strings só por chave.
6) Save versionado com CRC32: persiste idioma, configuração de
botões de toque, remapeamento, slots customizados e progresso
mínimo; fechar e reabrir restaura tudo.
7) Slow-mo só como proposta em dado editável (gatilho, duração,
fator; partida do cálculo: 0,8 s a 0,30× em quebra de postura/
esquiva perfeita), sem pausar o timer do combo. Não trate como
cânone fechado.

Aceite (com evidência): kit completo executável por teclado, gamepad
e toque simulado; cooldowns/custos/contagem multi-tick conferem com
o dado (teste automatizado); trocar golpe de slot persiste após
reiniciar e muda o HUD; poção cura 35% pela ação própria nas três
entradas; Ultimate sai 1–2× numa luta longa de arena usando Slots
normalmente e nunca é obrigatório para vencer; HUD legível nas duas
proporções com capturas; save restaura configuração e slots.

Testes: novos no ctest para cooldown/custo de aura, contagem
multi-tick, poção e persistência. ctest SEM REGRESSÃO bloqueante:
total ≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas. Validador de
dados exit 0. Smoke headless.

Entregue: build + como rodar, diff, saída do ctest (antes/depois),
capturas do HUD e da tela de slots, telemetria de uma sessão com kit
completo, divergências e fora de escopo. Fases 1–10 são o Marco 2 —
não antecipe.
```

## Prompt 7 — Arena de playtest de feel + ajuste só de números

- **Objetivo:** deixar a rodada 1 do playtest de feel pronta e
  instrumentada para o autor (e 3–5 jogadores de ação 2D) julgarem
  responsividade, hitstop, janela de combo e slow-mo.
- **Entrada:** arena dos Prompts 5–6; retomada 04 §c.1 (rodada 1),
  §c.4 (métricas/limiares e parâmetros de feel), §c.5 (telemetria).
- **Saída esperada:** build de playtest identificada (versão/commit) +
  roteiro executável + relatório de telemetria; depois do retorno do
  autor, **ajuste só de números em dado** (um parâmetro por vez,
  registrado valor/motivo/resultado).
- **Critérios de aceite verificáveis:** sequência da rodada 1 jogável
  sem ajuda (1 Galho → 3 Galhos → 1 Cascudo); telemetria registra por
  sessão tempo, mortes/causa, uso de cada golpe com acerto/erro, maior
  combo e motivo da quebra, poções, fps; parâmetros de feel todos em
  dado editável (velocidade, gravidade, esquiva, hitstop, slow-mo),
  nenhum hardcoded; janela de combo permanece 1,6 s (só muda com ordem
  do autor).
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas;
  validador exit 0 após qualquer ajuste de número (HP travado pelo
  validador exige atualizar CSV e esquema juntos, só o HP).

```text
Blood Song — Marco 1, Prompt 7: preparar a rodada 1 do playtest de
feel e, após o retorno do autor, ajustar SOMENTE números em dado.

Contexto: Alaric jogável com kit completo na arena (Prompts 5–6).
Esta etapa não cria fase, personagem nem golpe novo; ela instrumenta
e calibra. Cânone de feel: janela de combo fixa de 1,6 s (só muda com
ordem expressa do autor — calibra-se o que a alimenta: tempo de
golpe, hitstop, slow-mo proposto); gravidade Castlevania; dano
localizado legível com grau de sangue ainda pendente do autor
(placeholder mínimo). Não troque de motor; 16 chefões, não 8.

Entrada (Blvckbirdie/Symphony-of-Blood): docs/retomada-2026-12-24/
04-level-qa.md seções c.1 (formato da rodada 1), c.4 (métricas,
limiares e parâmetros a calibrar um por vez) e c.5 (telemetria
mínima local); dados/ + ferramentas/ (validador e pipeline).

Faça, nesta ordem:
1) Sequência da rodada 1 na arena: 1 Galho-Vivo, depois 3 Galhos,
depois 1 Cascudo Apodrecido, sem texto de instrução longo; build
identificada por versão/commit na tela de título ou no relatório.
2) Telemetria local completa por sessão (arquivo local, sem dado
pessoal, sem conta): tempo, mortes e causa, dano recebido por fonte,
poções usadas, uso de cada golpe (N-N-N, cima, frente, baixo, Slots
1–4, esquiva) com acerto/erro, maior combo e motivo da quebra, fps
médio/mínimo. A ficha do playtest referencia build/commit e o arquivo
de telemetria de cada sessão.
3) Garanta que TODOS os parâmetros de feel vivem em dado editável
(CSV→JSON ou arquivo de tuning versionado gerado dele): velocidade
de corrida, gravidade assimétrica, pulo, esquiva/invulnerabilidade,
tempos de golpe, hitstop, slow-mo proposto (gatilho/duração/fator).
Prove trocando um valor e reiniciando sem recompilar gameplay.
4) Entregue o roteiro curto da sessão (o que observar, sem explicar
golpe antes da hora, registrar 3 tentativas antes de ajudar) e PARE
para o playtest do autor. Não ajuste número nenhum antes do retorno.
5) Após o retorno do autor: ajuste um parâmetro por vez, registrando
valor antigo, valor novo, motivo e resultado observado; rode o
validador de dados (exit 0) e o ctest a cada ajuste. Se um ajuste
pedir HP de chefão diferente do cálculo hits×HP, atualize
dados/chefoes.csv e o esquema do validador juntos, mexendo só no HP,
e registre como recalibragem pós-playtest.

Aceite: sequência da rodada 1 jogável de ponta a ponta; telemetria
gerada e legível por sessão; nenhum parâmetro de feel hardcoded
(prova do item 3); relatório de ajustes (quando houver) com
valor/motivo/resultado por parâmetro. ctest SEM REGRESSÃO
bloqueante: total ≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas.

Entregue: build de playtest + como rodar, roteiro da sessão, exemplo
de telemetria, lista dos parâmetros de feel e onde vivem nos dados,
saída do ctest e, na segunda parte, o relatório de ajustes. Fases
1–10 são o Marco 2 — não antecipe sem o feel aprovado.
```

---

# Marco 2 — Fatia vertical 1–10 (portão do autor)

Pré-condição: feel do Marco 1 aprovado pelo autor. Regras do pacote da
fatia (retomada 04 §b.1): um conceito novo por vez — fases 1–8 estreiam
no máximo um golpe e um lacaio; fase 9 combina; fase 10 examina
(chefão). Nenhum lacaio antes da sua fase de estreia; Musgo-Corpo e
Cobra da Floresta **não** aparecem na fatia. Bonecos de treino não
contam no total, não dão aura e não matam. Totais: **110 lacaios nas
fases 1–9** (6+9+8+11+14+13+13+18+18) + Guardião e até 4 Galhos
invocados na fase 10. Pressão: máx. ativos por fase conforme dado; no
máx. 2 corpo a corpo atacando ao mesmo tempo nas fases 1–6, 3 nas 7–9;
no máx. 1 controle/suporte por vez; Cascudo conta 2 vagas. Estrutura
interna de cada fase: **3–4 salas contínuas** (direção do autor
2026-12-25) com **travessia pelo limiar sem carregamento nem fade**,
sala adjacente pré-carregada, HUD/cronômetro/momento preservados,
indicador "GO" na borda e, na fase 10, cinemática curta de entrada do
Guardião sem HUD antes da barra do chefão (ficha §7.6; detalhe em
`docs/direcao-sistemas-telas-2026-12-25.md` §6.1).

## Prompt 8 — Fases 1–9 completas (ondas, checkpoints, ensino)

- **Objetivo:** as nove fases da fatia jogáveis de ponta a ponta, com a
  ordem de ensino travada.
- **Entrada:** `dados/fases.csv`, `dados/fase_ondas.csv`,
  `dados/inimigos.csv`, `dados/ataques.csv` + JSON gerado; retomada 04
  §b.2 (7 lacaios corrigidos) e §b.3 (fases 1–10: encontros,
  checkpoints, recompensas); cenários 1–2 (assets do Pacote 0 ou
  placeholder no formato final); ficha técnica estética §6 (cenários).
- **Saída esperada:** fases 1–9 completas e encadeadas (mapa/seleção,
  morte/vitória, save de progresso), desbloqueios de Slots/Ultimate
  nas fases 5–8 conforme o dado.
- **Critérios de aceite verificáveis:**
  - Estreias na ordem: 1 neutro+Galho-Vivo · 2 frente+Sapo-Gigante
    Venenoso (não voa: cospe e salta para longe) · 3 cima+Névoa-
    Espectral (marca a linha, vulnerável 1,2 s após passar) · 4
    baixo+Raiz-Subterrânea (não explode: agarra os pés; esmagamento no
    montículo a expõe) · 5 Slot 1+Inseto-Carne (enxame que gruda e
    lentifica; giro dispersa) · 6 Slot 2+Espírito da Árvore Morta
    (suporte que cura 18/6 s, interrompível) · 7 Slot 3+Cascudo
    Apodrecido · 8 Ultimate, nenhum lacaio novo · 9 nenhuma regra nova.
  - Ondas somam os totais do dado por fase (6/9/8/11/14/13/13/18/18 =
    110) e respeitam teto de ativos e regras de pressão acima;
    checkpoint nunca obriga repetir > 90 s de conteúdo dominado;
    plataformas críticas ≥ 2,2 m; cair em vão de tutorial devolve à
    margem sem dano onde o pacote manda.
  - Recompensas e desbloqueios conforme o dado (Slot 1 na 5, Slot 2 na
    6, Slot 3 na 7, Ultimate na 8); nenhuma fase comum exige Ultimate,
    farm ou conhecimento externo; duração alvo 3–5 min/fase comum.
  - **Travessia de salas (ficha §7.6):** cada fase em 3–4 salas;
    cruzar o limiar (arco/vão) **sem tela de carregamento nem fade**,
    sala adjacente pré-carregada, HUD/cronômetro visíveis e momento
    do salto/dash preservado na travessia; indicador "GO" com seta na
    borda ao liberar a sala, some ao cruzar; continuidade de
    arquitetura/paleta entre salas. Provado em passagem registrada
    cruzando ao menos um limiar correndo e um com dash/pulo.
  - 60 fps nas cenas da fatia (desktop; aparelho de referência se o
    spike já julgou); zero bug de bloqueio de progresso, queda infinita
    ou checkpoint inválido em passagem completa registrada.
- **Testes:** testes automatizados de contagem de ondas/tetos a partir
  do JSON; **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas;
  validador exit 0; smoke headless; telemetria por fase ligada.

```text
Blood Song — Marco 2, Prompt 8: fases 1–9 da fatia vertical
completas e jogáveis de ponta a ponta no Umbra25D. A fase 10
(Guardião) é o próximo prompt.

Pré-condições: Marco 1 aceito (Alaric com kit completo, feel
aprovado). Cânone da fatia: só Alaric jogável; um conceito novo por
vez; nenhum lacaio antes da sua fase de estreia; Musgo-Corpo e Cobra
da Floresta NÃO aparecem na fatia (estreia nas fases 11–30); bonecos
de treino não contam no total, não dão aura e não matam. Não invente
lacaio, golpe, fase ou história. Não troque de motor. Não escale
além da fase 10.

Entrada (Blvckbirdie/Symphony-of-Blood): dados/fases.csv, dados/
fase_ondas.csv, dados/inimigos.csv, dados/ataques.csv e o JSON
gerado por ferramentas/csv_para_umbra.py; docs/retomada-2026-12-24/
04-level-qa.md b.2 (comportamento corrigido dos 7 lacaios) e b.3
(fases 1–9: encontros, checkpoints, recompensas, totais);
referencias-design/ficha-tecnica/FICHA-TECNICA-ESTETICA.md (cenários
1–2; placeholder no formato final se o asset final não estiver no
caminho combinado — registre o que é placeholder). Número de
gameplay vem do dado, nunca hardcoded; divergência é reportada.

Implemente as fases 1–9 encadeadas (mapa/seleção de fases, telas de
morte/vitória, save de progresso, strings só por chave pt-BR), com a
ordem de ensino travada:
Fase 1 neutro N-N-N + Galho-Vivo (total 6) · Fase 2 frente/investida
+ Sapo-Gigante Venenoso (9; o Sapo NÃO voa: infla a garganta, cospe
veneno de margem/plataforma e salta para longe se você fechar
distância) · Fase 3 cima/lançador + Névoa-Espectral (8; materializa
e marca a linha antes de atravessar, vulnerável 1,2 s depois) ·
Fase 4 baixo/esmagamento + Raiz-Subterrânea (11; NÃO explode:
montículo telegrafado, surge e agarra os pés; esmagamento sobre o
montículo a expõe atordoada e quebra piso de raízes) · Fase 5 Slot 1
desbloqueado + Inseto-Carne (14; enxame que persegue devagar, gruda
e lentifica; o giro dispersa; máx. 1 enxame ativo) · Fase 6 Slot 2
desbloqueado + Espírito da Árvore Morta (13; suporte atrás dos
aliados, cura 18 a cada 6 s com feixe visível, interrompível por
dano pesado/lançador/esmagamento) · Fase 7 Slot 3 desbloqueado +
Cascudo Apodrecido (13; conta 2 vagas de pressão, guarda aberta
1,5 s após a pancada) · Fase 8 Ultimate desbloqueado, nenhum lacaio
novo (18; Ultimate é escolha forte, nunca obrigação) · Fase 9
nenhuma regra nova (18; combina tudo, antecâmara com checkpoint,
cura e preparação de slots).
Totais por fase somam 110 lacaios nas fases 1–9 e devem conferir com
fase_ondas.csv onda a onda. Respeite: teto de ativos por fase do
dado; máx. 2 corpo a corpo atacando ao mesmo tempo nas fases 1–6 e 3
nas 7–9; máx. 1 controle/suporte por vez; inimigo não ataca fora de
tela; telegrafia ≥0,45 s (pesados ≥0,75 s); plataformas críticas
≥2,2 m; checkpoint nunca obriga repetir >90 s de conteúdo dominado;
recompensas conforme o dado; duração alvo de 3–5 min por fase comum;
nenhuma fase exige Ultimate, farm ou conhecimento externo.

Aceite (com evidência): passagem completa 1–9 registrada (vídeo ou
telemetria + relatório), sem bug de bloqueio de progresso, queda
infinita ou checkpoint inválido; contagem de ondas/tetos conferida
por teste automatizado a partir do JSON; cada estreia ensina sem
texto longo (o encontro força o uso do golpe novo); 60 fps nas cenas
da fatia no desktop (e no aparelho de referência, se o spike já
julgou); morte devolve ao checkpoint com aura/poções conforme a
regra do dado.

Testes: automatizados de ondas/tetos/estreias a partir dos dados;
ctest SEM REGRESSÃO bloqueante: total ≥10.097 checks (ou ≥ piso do
bootstrap), 0 falhas. Validador de dados exit 0. Smoke headless.

Entregue: build + como rodar, diff, saída do ctest (antes/depois),
relatório da passagem completa com tempos/mortes por fase da
telemetria, lista de placeholders e divergências. Guardião/fase 10
é o próximo prompt — não antecipe.
```

## Prompt 9 — Fase 10: Guardião da Floresta (65/35%, invoca Galho-Vivo)

- **Objetivo:** a luta-exame da fatia, nos números calculados.
- **Entrada:** `dados/chefoes.csv` (Guardião), `dados/fases.csv` /
  `fase_ondas.csv` (fase 10), cálculo hits×HP §4.2/§10; retomada 04
  §b.3 fase 10 (padrões e janelas) — **com HP 850 do cálculo, não os
  650 antigos da retomada**.
- **Saída esperada:** fase 10 completa, do checkpoint de antecâmara à
  tela de resultados.
- **Critérios de aceite verificáveis:**
  - Guardião **850 HP**, sem fraqueza a fogo (nem a aura — P-A5), não é
    lançado, sem dano de contato passivo alto; barra de chefão com
    nome e marcas **65%/35%**.
  - Fase A (100–65%): pancada de galho 16 (telegrafia 0,80 s, janela
    de punição 1,4 s), erupção de raízes 12 + prisão 0,7 s (zonas
    marcadas 0,75 s), pisada com onda 14 (0,70 s). Fase B (65–35%):
    soma investida de cipós 12/cipó (0,60 s) e **invoca Galho-Vivo:
    até 2 simultâneos, até 4 no total, só nesta fase**, com janela de
    1,8 s após invocar. Fase C (<35%): sequências mais rápidas, raízes
    em padrão duplo, pisada + cipós, **sem invocações novas**. Máx. 3
    ativos contando o chefão. (Danos/telegrafias = valores do dado;
    divergência é reportada.)
  - Chefão nunca intocável por mais de 1,4 s seguidos fora de transição
    de fase da luta (regra de ponte do cálculo, para o combo de 1,6 s
    existir); Ultimate nunca pula uma fase inteira da luta; nenhuma
    morte por golpe único a partir de HP cheio.
  - Checkpoint imediatamente antes da arena (cura, poções repostas até
    o mínimo de 2, preparação de slots); recompensa e tela de
    resultados conforme o dado; duração alvo da fase 120–210 s.
  - **Entrada na arena pelo limiar (ficha §7.6):** da antecâmara para
    a sala do Guardião **sem tela de carregamento nem fade**, sala
    pré-carregada; ao cruzar, **HUD some para cinemática curta de
    apresentação** do Guardião e volta com a barra do chefão;
    cronômetro/momento preservados na travessia. Cinemática é
    apresentação, não loading; duração/skip conforme dado/design do
    Marco 2, registrados no relatório.
  - Telemetria da luta: duração, hits contados, maior combo, uptime,
    Ultimates usados, mortes por ataque, invocações enfrentadas.
- **Testes:** testes automatizados de limiares/invocação/janelas a
  partir de fixture; **`ctest` sem regressão ≥ 10.097 checks**, 0
  falhas; validador exit 0.

```text
Blood Song — Marco 2, Prompt 9: fase 10, Guardião da Floresta, a
luta-exame da fatia vertical, no Umbra25D.

Pré-condição: fases 1–9 aceitas (Prompt 8). Cânone: Guardião da
Floresta é o chefão da fase 10, com 850 HP pelo cálculo hits×HP
(atenção: documentos antigos citam 650 — vale 850; se o dado trouxer
outro valor, reporte a divergência e pare). Sem fraqueza a fogo e
sem fraqueza por aura (decisão pendente do autor: nenhuma fraqueza
exigida ou premiada). 16 chefões no jogo, não 8 — aqui só o Guardião
é implementado. Não invente padrão, fase da luta ou recompensa. Não
troque de motor; não escale além da fase 10.

Entrada (Blvckbirdie/Symphony-of-Blood): dados/chefoes.csv,
dados/fases.csv, dados/fase_ondas.csv e o JSON gerado;
docs/propostas/calculo-hits-hp.md (HP, regra de ponte do combo,
telemetria de chefão); docs/retomada-2026-12-24/04-level-qa.md b.3
fase 10 (padrões, telegrafias, janelas). Número vem do dado, nunca
hardcoded.

Implemente a fase 10 completa: checkpoint imediatamente antes da
arena (cura, poções repostas até o mínimo de 2, preparação de
slots), arena, luta e tela de resultados com a recompensa do dado.
A luta, nos valores do dado (partida abaixo):
- Guardião 850 HP, não é lançado, sem dano de contato passivo alto;
barra de chefão inferior central com nome e marcas de fase 65%/35%;
máx. 3 ativos contando o chefão.
- Fase A (100–65% HP): pancada de galho 16 (telegrafia 0,80 s,
janela de punição 1,4 s), erupção de raízes 12 + prisão 0,7 s com
zonas marcadas 0,75 s antes, pisada com onda no chão 14
(telegrafia 0,70 s).
- Fase B (65–35%): soma investida de cipós 12 por cipó (telegrafia
0,60 s) e INVOCA Galho-Vivo: até 2 simultâneos, até 4 no total, só
nesta fase, com pausa/janela de 1,8 s após invocar.
- Fase C (abaixo de 35%): sequências mais rápidas, raízes em padrão
duplo, pisada + cipós combinados, SEM invocações novas.
Regras da conta: o chefão nunca fica intocável por mais de 1,4 s
seguidos fora da transição de fase da luta (a janela de combo de
1,6 s precisa de ponte); Ultimate (60 de dano) nunca pula uma fase
inteira da luta; nenhum golpe mata o jogador a partir de HP cheio;
a luta deve ser vencível sem Ultimate e sem farm; duração alvo da
fase: 120–210 s. Telemetria da luta: duração, hits contados, maior
combo, uptime (tempo com hit nos últimos 0,6 s ÷ duração),
Ultimates usados, mortes por ataque, invocações enfrentadas, uso da
janela pós-invocação.

Aceite (com evidência): luta completa jogável e vencível sem
Ultimate; limiares 65%/35% disparam as fases A/B/C uma única vez
cada; invocação respeita ≤2 simultâneos / ≤4 no total e só na fase
B, com a janela de 1,8 s; telegrafias e janelas nos tempos do dado
(teste automatizado ou medição registrada); barra de chefão com
marcas legível; morte devolve ao checkpoint da antecâmara com poções
repostas; telemetria da luta gerada.

Testes: automatizados de limiares, teto de invocação e janelas a
partir de fixture de dados. ctest SEM REGRESSÃO bloqueante: total
≥10.097 checks (ou ≥ piso do bootstrap), 0 falhas. Validador de dados
exit 0. Smoke headless.

Entregue: build + como rodar direto na fase 10, diff, saída do ctest
(antes/depois), telemetria de pelo menos uma vitória e uma derrota,
capturas da barra de chefão nas três fases da luta, divergências e
fora de escopo. Menus/save/áudio finais da fatia são o próximo
prompt.
```

## Prompt 10 — Fechamento da fatia: menus, save, diálogos 1–10 e áudio P0

- **Objetivo:** a fatia apresentável de ponta a ponta, sem conteúdo
  novo inventado.
- **Entrada:** telas/UI do Prompt 3; diálogos existentes das fases 1–10
  (41 chaves a remapear nomes, conforme narrativa fechada em docs/decisoes-2026-12-24/narrativa-issue8.md); plano de
  áudio P0 (tema Estágio 1, Guardião, kit do Alaric, ambientes) — hoje
  **nenhum arquivo de áudio existe**; save do Prompt 6.
- **Saída esperada:** fluxo completo título → mapa → fases 1–10 →
  resultados, com save de progresso, diálogos por chave e ganchos de
  áudio testados (arquivos P0 se fornecidos; placeholder silencioso/
  licenciado marcado, se não).
- **Critérios de aceite verificáveis:**
  - Fluxo completo sem beco: principal, mapa/seleção (fases 1–10,
    bloqueadas além da fatia sem inventar conteúdo), preparação de
    slots, pausa, opções (idioma, botões de toque, remapeamento,
    acessibilidade básica), morte, vitória, resultados; tudo por
    chave pt-BR, navegável sem mouse e por toque.
  - Save persiste progresso (fases liberadas/concluídas, slots,
    configuração) após fechar/reabrir, no desktop e no diretório do
    app Android se o spike pousou; save corrompido não quebra o jogo
    (CRC32 detecta e oferece recomeço).
  - Diálogos 1–10 só com texto já existente remapeado para os nomes
    reais, por chave; **nenhuma fala nova inventada**; o que depender
    da issue 8 fica marcado como pendente no relatório.
  - Áudio: ganchos por evento (golpes do Alaric, telegrafias,
    ambiente, tema do estágio, Guardião) com loop/camadas conforme a
    capacidade confirmada do motor; arquivos P0 integrados se
    fornecidos, senão placeholder marcado e lista do que falta —
    **não compor tema novo por conta própria**.
  - 60 fps na fatia; nenhum texto em imagem; nenhuma string literal
    nova de UI no diff.
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas;
  validador de strings e de dados exit 0; smoke headless do fluxo.

```text
Blood Song — Marco 2, Prompt 10: fechamento da fatia vertical 1–10
(menus, save, diálogos existentes, ganchos de áudio P0) no Umbra25D.
Nenhum conteúdo novo além da fatia.

Pré-condições: fases 1–9 (Prompt 8) e Guardião (Prompt 9) aceitos.
Cânone: fatia = fases 1–10 com Alaric; além disso, nada é liberado
nem inventado nesta etapa (fases 11+ aparecem bloqueadas ou nem
aparecem — sem inventar nome, arte ou texto delas). Diálogos novos
dependem das propostas narrativas da issue 8, ainda não decididas
pelo autor: NÃO escreva fala nova. Não componha música nova. Não
troque de motor; 16 chefões, não 8.

Entrada (Blvckbirdie/Symphony-of-Blood): sistema de texto/UI/
localização do Prompt 3 e telas já existentes; chaves de diálogo das
fases 1–10 já existentes no projeto (remapear nomes antigos para os
nomes reais: Alaric von Kreiger etc.); dados/ + ferramentas/;
docs/retomada-2026-12-24/06-narrativa-audio.md (plano de áudio) e
04-level-qa.md. Strings só por chave pt-BR; texto em imagem é
proibido.

Implemente:
1) Fluxo completo sem beco: título/principal → mapa/seleção das fases
1–10 → preparação de slots → fase → pausa/opções (idioma, tamanho/
opacidade/espelhado dos botões de toque, remapeamento de teclado/
gamepad, acessibilidade básica) → morte/vitória → resultados →
voltar ao mapa. Navegável por teclado, gamepad e toque; botões de
toque ≥64 px; poção continua em ação própria.
2) Save de progresso versionado com CRC32: fases liberadas/
concluídas, slots customizados, configuração; fechar/reabrir
restaura; save corrompido é detectado e oferece recomeço sem
crash. No Android (se o spike pousou), save no diretório do app.
3) Diálogos das fases 1–10 somente com o texto já existente,
remapeado para os nomes reais e servido por chave, na caixa de
diálogo do Prompt 3 (nome, quebra de linha, avançar, retrato
opcional). Liste no relatório cada chave que depender da decisão da
issue 8 em vez de inventar substituto.
4) Áudio P0 por gancho de evento: golpes do Alaric, telegrafias de
inimigo/chefão, ambiente das fases 1–10, tema do Estágio 1 e do
Guardião — usando loop/camadas/vozes conforme a capacidade
confirmada do motor no bootstrap. Se os arquivos P0 forem
fornecidos no caminho combinado, integre-os; se não forem, deixe
placeholder silencioso ou licenciado claramente marcado, com a lista
exata dos arquivos que faltam (nome do evento, loop ou one-shot,
duração alvo). Não gere tema musical novo.

Aceite (com evidência): fluxo título → fase 10 → resultados →
mapa sem beco, nas três entradas; save restaura progresso e
configuração após reiniciar e sobrevive a save corrompido de teste;
diálogos acentuados corretos por chave, sem fala inventada (diff de
strings conferível); ganchos de áudio disparam nos eventos certos
(log ou teste), com a lista de arquivos P0 faltantes se for o caso;
60 fps na fatia; nenhuma string literal nova de UI no diff.

Testes: ctest SEM REGRESSÃO bloqueante: total ≥10.097 checks (ou ≥
piso do bootstrap), 0 falhas; novos testes para save/progresso e
fluxo de telas onde testável. Validadores de dados e de strings exit
0. Smoke headless do fluxo completo.

Entregue: build + como rodar, diff, saída do ctest (antes/depois),
capturas das telas, lista de chaves pendentes da issue 8, lista de
áudio P0 integrado/faltante, placeholders restantes e divergências.
O próximo passo é o playtest do portão — não escale nada.
```

## Prompt 11 — Build de playtest do portão + pacote de evidências

- **Objetivo:** entregar a fatia pronta para a rodada 2 do playtest
  (5–8 jogadores por plataforma, 35–50 min) e o material para o autor
  julgar o portão.
- **Entrada:** fatia fechada (Prompt 10); retomada 04 §c.2–c.6
  (tarefas, perguntas, métricas/limiares, telemetria, critério do
  portão); cálculo hits×HP §10 (telemetria de chefão).
- **Saída esperada:** builds identificadas (versão/commit) para PC, Android e iOS — as três plataformas jogáveis da fatia; se o
  spike julgou, Android; roteiro da sessão; telemetria por
  jogador×fase; relatório de evidências contra o critério do portão.
  Depois do playtest: ajuste só de números/trecho afetado + reteste.
- **Critérios de aceite verificáveis (critério do portão, retomada 04
  §c.6):** maioria conclui 1–10 sem ajuda externa; medianas de 3–5
  min/fase comum; nenhum encontro concentra mortes repetidas sem
  leitura; todos os golpes usados naturalmente; Guardião vencível sem
  Ultimate e sem farm; 60 fps no aparelho de referência; zero bug de
  bloqueio. Falhou em qualquer item = ajuste + reteste do trecho,
  **não** avanço para estágios 2–5.
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas;
  validadores exit 0; build reproduzível a partir do relatório.

```text
Blood Song — Marco 2, Prompt 11: build de playtest do portão da
fatia vertical 1–10 + pacote de evidências. Este prompt NÃO cria
conteúdo novo e NÃO escala o jogo: ele prepara o julgamento do autor.

Contexto: fatia 1–10 fechada (Prompts 8–10). O portão é o playtest
aceito pelo autor; sem portão aberto, é proibido produzir fases
11–151, heróis 2–5 jogáveis ou cenários 3–10. Não invente história,
personagem ou número para "melhorar" a fatia antes do playtest.

Entrada (Blvckbirdie/Symphony-of-Blood): docs/retomada-2026-12-24/
04-level-qa.md seções c.2 a c.6 (tarefas e registro por fase,
perguntas, métricas e limiares, telemetria, critério de aceite do
portão) e docs/propostas/calculo-hits-hp.md seção 10 (telemetria
mínima por luta de chefão).

Faça, nesta ordem:
1) Build de playtest identificada (versão/commit visível), PC com
teclado e gamepad no PC, toque no mobile e, se o spike julgou sucesso, APK/TestFlight nos aparelhos e build de PC no
aparelho de referência. Build reproduzível a partir do relatório
(comandos exatos).
2) Telemetria local por jogador × fase, sem dado pessoal e sem
conta: tempo, mortes e causa, dano recebido por fonte, poções
usadas, uso de cada golpe (N-N-N, cima, frente, baixo, Slots 1–4,
esquiva) com acerto/erro, maior combo e motivo da quebra, quedas de
plataforma, pontos de confusão; no mobile, toques errados e botão
acionado sem intenção; no Guardião, duração, hits contados, maior
combo, uptime, Ultimates, mortes por ataque, invocações enfrentadas
e uso das janelas (pós-pancada 1,4 s, pós-invocação 1,8 s); fps
médio/mínimo por cena. Cada sessão gera arquivo referenciável pela
ficha do playtest.
3) Roteiro curto da sessão (rodada 2: fases 1–10, pausa só entre
fases, não explicar golpe antes da fase que o ensina, registrar 3
tentativas antes de ajudar, perguntas após as fases 3, 6 e 10
conforme a retomada 04 c.3) e PARE para o playtest com o autor.
4) Após o playtest: compile as evidências contra o critério do
portão (maioria conclui 1–10 sem ajuda; medianas de 3–5 min/fase
comum; nenhum encontro com mortes repetidas sem leitura; todos os
golpes usados naturalmente; Guardião vencível sem Ultimate e sem
farm; 60 fps no aparelho de referência; zero bug de bloqueio de
progresso/queda infinita/checkpoint inválido), item a item, com os
números da telemetria. Se algum item falhar, proponha ajuste SOMENTE
de números em dado ou do trecho afetado, um parâmetro por vez com
valor/motivo/resultado, e prepare o reteste do trecho — nunca avance
para estágios 2–5 com o portão fechado.

Testes: ctest SEM REGRESSÃO bloqueante: total ≥10.097 checks (ou ≥
piso do bootstrap), 0 falhas. Validadores de dados e strings exit 0.

Entregue: build(s) + como instalar/rodar, roteiro da sessão,
exemplo de telemetria, e depois do playtest o relatório de
evidências item a item contra o critério do portão, com ajustes
propostos se houver. A decisão de abrir o portão é do autor.
```

## ⛔ PORTÃO DO AUTOR — pare aqui

A fatia vertical 1–10 só libera escala com o **playtest aceito pelo
autor** (critério na retomada 04 §c.6, reproduzido no Prompt 11).
Sem portão: nenhum prompt abaixo é executado, nenhuma produção em
escala começa, e o trabalho volta para ajuste + reteste do trecho
afetado. Com o portão aberto, cada marco abaixo ainda exige o pacote
de design correspondente fechado deste lado (Amy) antes da entrega —
os prompts de escala são esqueletos resumidos, a detalhar nesse
momento com as decisões então vigentes (issue 8, heróis 2–5,
fraquezas por aura, progressão/economia).

---

# Escala — Marcos 3 a 5 (resumidos; SOMENTE após o portão do autor)

> **NÃO EXECUTAR** nenhum prompt desta seção antes do portão da fatia
> vertical aberto pelo autor. Cada marco entra com pacote de design
> fechado aqui (Amy) no mesmo formato objetivo: entrada no repo, saída
> esperada, aceite verificável, `ctest` sem regressão ≥ 10.097 checks.
> Dados além da fatia (`docs/propostas/dados-alem-da-fatia/`: heróis
> 5/5, lacaios 45/45, chefões 16/16, fases 151/151 em estrutura, 135
> ataques, 1.369 ondas) são **proposta testada** — só viram dado
> oficial por decisão/merge, marco a marco.

## Prompt 12 — Marco 3: Estágio 1 completo e sistemas ⛔ pós-portão

- **Objetivo:** fases 11–30 com Senhor da Floresta (humano, fase 30),
  desbloqueios, customização de slots completa, progressão/economia
  **se o autor aprovar o sistema** (P-A7), acessibilidade e
  localização ampliadas; arte do estágio (cenários 1–2 com textura
  viva, GIFs revisados).
- **Entrada:** pacote de design do Marco 3 fechado (level design fino
  11–30, ficha do Senhor da Floresta, sistema de progressão aprovado
  ou explicitamente fora); dados promovidos do Estágio 1; HP do
  cálculo hits×HP para os chefões do estágio.
- **Saída esperada:** Estágio 1 completo jogável, sistemas aprovados
  integrados, telemetria e relatório por fase/chefão.
- **Critérios de aceite:** mesmo padrão da fatia (ordem de ensino,
  tetos de pressão, telegrafias, duração por fase, chefão vencível sem
  farm, 60 fps PC + aparelho de referência); nenhum número hardcoded;
  nenhuma fraqueza por aura sem decisão do autor (P-A5).
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas;
  validadores exit 0; playtest do estágio com o autor.

```text
Blood Song — Marco 3 (SOMENTE com o portão da fatia 1–10 aberto pelo
autor; sem isso, pare e reporte): Estágio 1 completo, fases 11–30,
no Umbra25D.

Cânone: 151 fases/5 estágios, 45 lacaios, 10 cenários, 16 chefões —
neste marco só o Estágio 1 fecha, com o Senhor da Floresta (chefão
humano da fase 30) nos números do cálculo hits×HP que estiverem nos
dados promovidos. Musgo-Corpo e Cobra da Floresta estreiam neste
trecho conforme o pacote de design do marco. Não invente lacaio,
chefão, fase, história ou sistema: progressão/economia só entra se o
pacote do marco trouxer o sistema aprovado pelo autor; fraqueza por
aura só se decidida. Não troque de motor.

Entrada: pacote de design do Marco 3 no Blvckbirdie/Symphony-of-
Blood (caminhos indicados na entrega do marco), dados promovidos do
Estágio 1 em dados/ + JSON gerado, docs/propostas/calculo-hits-hp.md.
Número vem do dado, nunca hardcoded; divergência é reportada.

Implemente fases 11–30 encadeadas ao mapa/save existentes, com o
mesmo padrão da fatia (ensino um conceito por vez, tetos de ativos/
pressão, telegrafia ≥0,45 s e ≥0,75 s nos pesados, checkpoints que
não repetem >90 s dominados, recompensas do dado), o chefão da fase
30 com fases de luta e janelas do pacote, desbloqueios e
customização de slots conforme o dado, e os sistemas aprovados no
pacote (progressão/economia, acessibilidade, localização) — nada
além do pacote.

Aceite: Estágio 1 completo jogável de ponta a ponta a 60 fps (PC e
aparelho de referência), chefão vencível sem farm, telemetria por
fase e da luta do chefão, nenhum bug de bloqueio. ctest SEM
REGRESSÃO bloqueante: total ≥10.097 checks (ou ≥ piso vigente), 0
falhas. Validadores exit 0.

Entregue: build + como rodar, diff, saída do ctest (antes/depois),
relatório de passagem e telemetria, placeholders e divergências.
Estágios 2–5 são o Marco 4 — não antecipe.
```

## Prompt 13 — Marco 4: Estágios 2 a 5 e heróis 2–5 ⛔ pós-portão

- **Objetivo:** conteúdo em escala dos Estágios 2–5: 36 lacaios
  restantes com ficha, chefões das fases 40–140 (incl. humanos 60/90/
  120, Anjo Caído 130, Besta Primordial 140), cenários 3–10, heróis
  2–5 jogáveis **conforme entrada narrativa decidida** (issue 8 fechada sob delegação;
  desbloqueio P-A6).
- **Entrada:** pacotes de design por estágio fechados (fichas em
  `docs/propostas/fichas-lacaios-estagios-2-5.md`,
  `fichas-chefoes-100-110-130-140.md`,
  `revisao-chefoes-cavaleiro-castelo-submundo.md` como base, promovidas
  e decididas); diálogos/áudio dos estágios; kits dos heróis 2–5
  aprovados (hoje proposta escalada do Alaric, DPS ±8%).
- **Saída esperada:** Estágios 2–5 jogáveis estágio a estágio, cada um
  com playtest e relatório próprios — nunca os quatro de uma vez sem
  conferência intermediária.
- **Critérios de aceite:** por estágio, o mesmo padrão da fatia; HP dos
  chefões conforme o cálculo (…3.650 Senhor do Castelo, 3.550 Guardião
  da Lava, 5.100 Senhor do Submundo, 6.100 Besta Primordial — conferir
  nos dados promovidos); herói novo só entra na fase e do jeito que o
  autor aprovou.
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas, a
  cada estágio; validadores exit 0.

```text
Blood Song — Marco 4 (SOMENTE com o portão da fatia aberto e o Marco
3 aceito; sem isso, pare e reporte): Estágios 2 a 5, um estágio por
vez, no Umbra25D.

Cânone: 151 fases/5 estágios, 5 heróis (Alaric von Kreiger, Roderick
Arthurion, Morgana Salem, Calenor Silvanthir, Borin Stonefist),
45 lacaios (9/estágio), 10 cenários (2/estágio), 16 chefões (humanos
nas fases 30/60/90/120; Anjo Caído 130; Besta Primordial 140;
Drácula 150 e Lúcifer 151 são o Marco 5, fora daqui). Heróis 2–5 só
viram jogáveis na fase e do jeito aprovados pelo autor no pacote do
marco (entrada narrativa da issue 8 decidida); sem essa decisão, o
estágio anda só com quem já é jogável e o relatório registra a
pendência. Não invente história, personagem, golpe, lacaio ou
chefão. Não troque de motor.

Entrada: pacote de design do estágio da vez no Blvckbirdie/
Symphony-of-Blood (fichas de lacaios/chefões promovidas, level
design fino, diálogos/áudio do estágio, cenários do estágio), dados
promovidos em dados/ + JSON gerado, cálculo hits×HP para o HP dos
chefões. Número vem do dado, nunca hardcoded; divergência é
reportada.

Implemente somente o estágio entregue no pacote: fases, lacaios com
o comportamento das fichas, chefões do estágio com fases de luta/
invocações/janelas das fichas, cenários do estágio, herói novo se
aprovado, diálogos/áudio por chave e gancho. Mesmo padrão da fatia:
ensino um conceito por vez, tetos de pressão, telegrafias,
checkpoints, 60 fps PC + aparelho de referência.

Aceite por estágio: estágio completo jogável de ponta a ponta,
chefões vencíveis sem farm, telemetria por fase e por luta, nenhum
bug de bloqueio, playtest do estágio com o autor antes do próximo.
ctest SEM REGRESSÃO bloqueante a cada estágio: total ≥10.097 checks
(ou ≥ piso vigente), 0 falhas. Validadores exit 0.

Entregue por estágio: build + como rodar, diff, saída do ctest
(antes/depois), relatório de passagem e telemetria, placeholders e
divergências. Não antecipe o estágio seguinte nem os chefões finais.
```

## Prompt 14 — Marco 5: Drácula, Lúcifer, builds finais Android+iOS+PC e lançamento ⛔ pós-portão

- **Objetivo:** fechar o jogo — Drácula (150) e Lúcifer (151) em duas
  formas, desfecho conforme proposta aprovada, builds finais completas
  nas três plataformas (Android, iOS e PC jogável),
  builds e lançamento.
- **Entrada:** pacote de design do final fechado (fichas das duas
  formas, desfecho da issue 8 fechado sob delegação); lançamento Android+iOS;
  piso de aparelho vigente do spike/port.
- **Saída esperada:** fases 150–151 completas, builds Windows/Android
  e iOS, QA final e pacote de lançamento nas três plataformas.
- **Critérios de aceite:** Drácula **7.350 HP** (3.400 + 3.950) e
  Lúcifer **8.400 HP** (3.800 humana + 4.600 demônio), limiar de forma
  0,5, conforme dados promovidos; combo atravessa a transição conforme
  a regra decidida (timer pausa na transição é proposta do cálculo);
  60 fps no piso de aparelho declarado; save/configuração íntegros nas
  builds finais.
- **Testes:** **`ctest` sem regressão ≥ 10.097 checks**, 0 falhas; QA
  final das 151 fases (passagem completa registrada); validadores
  exit 0.

```text
Blood Song — Marco 5 (SOMENTE com o portão da fatia aberto e os
Marcos 3–4 aceitos; sem isso, pare e reporte): final do jogo e
lançamento, no Umbra25D.

Cânone do final: Drácula na fase 150 em duas formas e Lúcifer na
fase 151 em duas formas (primeiro humana, depois demônio), HP pelo
cálculo hits×HP nos dados promovidos (referência: Drácula 7.350 =
3.400+3.950; Lúcifer 8.400 = 3.800+4.600; limiar de forma 0,5).
Desfecho somente conforme a proposta narrativa aprovada pelo autor
no pacote do marco — não invente final, fala ou cena. iOS só entra
se o autor decidiu; sem decisão, Android + PC e o relatório registra
a pendência. Não troque de motor.

Entrada: pacote de design do Marco 5 no Blvckbirdie/Symphony-of-
Blood (fichas das formas, desfecho aprovado, diálogos/áudio do
final), dados promovidos em dados/ + JSON gerado, piso de aparelho
vigente. Número vem do dado, nunca hardcoded; divergência é
reportada.

Implemente: fases 150 e 151 completas (antecâmara, checkpoint,
preparação, lutas em duas formas com transição conforme o pacote,
tela de resultados/desfecho aprovado); builds finais completas no piso
declarado (60 fps sustentados; mobile: toque multitouch, poção em ação
própria, gamepad Bluetooth opcional, suspender/retomar sem perda de
save; PC: janela/tela cheia, teclado/gamepad remapeáveis, alt-tab sem
perda de save); builds finais PC/Windows, Android e iOS reproduzí-
veis a partir do relatório; QA final com passagem completa das 151
fases registrada.

Aceite: as duas lutas vencíveis sem farm, com telemetria completa
(duração, hits, maior combo, uptime, Ultimates, mortes por ataque e
por forma); nenhuma forma pulada por um Ultimate; 60 fps no piso
declarado; save e configuração íntegros entre sessões nas builds
finais; zero bug de bloqueio na passagem completa. ctest SEM
REGRESSÃO bloqueante: total ≥10.097 checks (ou ≥ piso vigente), 0
falhas. Validadores exit 0.

Entregue: builds finais + como instalar/rodar cada uma, diff, saída
do ctest (antes/depois), relatório de QA das 151 fases, telemetria
das lutas finais, placeholders restantes (deve ser nenhum sem
registro) e divergências.
```

---

## Checklist de conferência do retorno (Amy/autor, a cada prompt)

1. Saída esperada entregue por completo? Evidência (números, capturas,
   telemetria, saída de comando) confere com os critérios de aceite?
2. `ctest` sem regressão (≥ 10.097 checks ou piso vigente) e validadores
   exit 0, quando aplicável?
3. Nenhum item da seção **O QUE NÃO FAZER** violado (invenção, 8
   chefões, escala antes do portão, sprite Copilot, troca de motor,
   cânone/número alterado em silêncio)?
4. Divergências reportadas foram decididas pelo autor ou registradas
   como pendência com placeholder — nunca absorvidas sem registro?
5. `andamento/` atualizado e próximo prompt liberado explicitamente?

*Fim do pacote — 16 prompts (0.1, 0.2, 1–14), do Pacote 0 de
consolidação ao Marco 5, com portão do autor entre a fatia vertical
1–10 e qualquer escala.*
