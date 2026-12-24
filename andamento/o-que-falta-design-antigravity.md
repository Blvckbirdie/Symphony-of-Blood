# Blood Song — O que falta na parte teórica/design para jogar ao Antigravity

> Auditoria de lacunas de 2026-12-24, no contexto confirmado pelo autor: **Amy é
> responsável pelo design e pela documentação aqui** (mais margem de criação,
> geração de documentos e uso de tokens); **o Antigravity é objetivo e faz a
> parte bruta** — motor e implementação — a partir de pacotes fechados. No
> Antigravity não houve correção/incremento de história ou personagens: só a
> criação do motor Umbra25D (jogo 2D com visuais 3D/2.5D).
>
> Fontes: `~/memory/topics/blood-song.md`, `lista-passos-conclusao.md`,
> `retomada/01–06`, `ficha-tecnica-estetica.md`, `calculo-hits-hp.md`,
> `fichas-chefoes-100-110-130-140.md`, `fichas-lacaios-estagios-2-5.md`,
> `revisao-chefoes-cavaleiro-castelo-submundo.md`, `especificacoes-motor/`,
> `validacao-umbra-descent.md`, `dados-alem-da-fatia/`, `migracao-csv/`,
> issues/PRs do Symphony-of-Blood e estado da animação relatado pela M.
> Proposta não é cânone; decisão do autor está marcada como tal.

## Resumo executivo

**A parte teórica para o Antigravity COMEÇAR já está essencialmente fechada.**
O que trava o início não é design novo: é **consolidar** o que existe —
revisar/mergear as PRs #10–#17, abrir a PR da migração CSV (branch pronta,
aguardando aprovação) e montar o **pacote objetivo de prompts em sequência**
(Marco 0 → fatia vertical → portão). Com isso ele começa pelas extensões do
motor (flipbook, texto/UI, spike mobile) e pela fatia vertical 1–10 com Alaric.

O restante das lacunas ou é decisão pontual do autor (grau de sangue, aparelho
mobile de referência, propostas narrativas da issue 8), ou só bloqueia
**escalar além da fatia** (heróis 2–5 jogáveis, level design 11–151 detalhado,
diálogos/áudio completos, cenários 3–10), ou anda **em paralelo** sem travar
(lacaios restantes dos GIFs, revisão de incongruências, cenários, áudio P1+).

## 1. O que já está fechado o bastante para ele começar

| Frente | Estado | Evidência |
|---|---|---|
| Motor | Umbra25D v1.1.0 criado pelo Antigravity no GitHub (ECS C++23, Vulkan 1.3, física 120 Hz, Combat2D, EnemyAI, câmera, áudio desktop, save CRC32, hot-reload). Demonstração `games/umbra_descent/` auditada como prova do motor, não como jogo. | `validacao-umbra-descent.md` (PR #14, enquadramento corrigido) |
| Cânone | 151 fases/5 estágios, 5 heróis de nomes reais, 45 lacaios, 10 cenários, 16 chefões (humanos 30/60/90/120; Drácula 150 e Lúcifer 151 em duas formas), PC+mobile, gótico à mão/Demon Slayer/dark cartoon, fatia 1–10 com Alaric e portão antes de escalar. | `memory/topics/blood-song.md`, `docs/decisoes.md` no repo |
| Combate | Direcional (neutro 3 cortes, cima lançador, frente investida, baixo esmagamento), janela de combo 1,6 s, Slots 1–3 customizáveis + Slot 4 Ultimate, poção em ação própria (+35% HP). Hits×HP calculado sob delegação: HP dos 16 chefões 850→8.400, progressão dano ×1,00→×3,65, HP herói 100→260. | `calculo-hits-hp.md` (PR #13) |
| Fatia vertical | Ordem de ensino travada (7 lacaios estreando 1–7), ondas somando 111, Guardião 65/35% invocando Galho-Vivo ≤2/≤4, roteiro de playtest com métricas. | `retomada/04-level-qa.md`, issue 5 |
| Dados | Migração CSV ao cânone testada (pipeline exit 0, idempotente, exemplo quebrado reprova com 11 erros) + dados além da fatia como proposta testada: heróis 5/5, lacaios 45/45, chefões 16/16, fases 151/151 em estrutura, 135 ataques, 1.369 ondas. | `migracao-csv/`, `dados-alem-da-fatia/` (PR #16) |
| Especificações das extensões | Três pacotes prontos para o Antigravity (flipbook 2D atlas+sidecar; texto/UI/localização pt-BR com acentos, botões ≥64 px; spike mobile Android com critérios prévios), cada um com bootstrap/inventário de APIs reais, menor extensão, aceite testável, ctest sem regressão ≥7.625 checks e prompt pronto. | `especificacoes-motor/` (PR #15) |
| Estética | Ficha técnica preenchida a partir dos documentos do jogo, com fonte por decisão e 14 propostas marcadas. | `ficha-tecnica-estetica.md` (PR #12) |
| Conteúdo | Fichas dos chefões 100/110/130/140, dos 36 lacaios dos Estágios 2–5 e revisão de Cavaleiro Amaldiçoado/Senhor do Castelo/Senhor do Submundo. | PR #11, PR #17 |
| Animação | 448 GIFs copiados para a conversa compartilhada; principais 180/180, chefões 112/112, lacaios 156/225; manifesto compartilhado. Fila de continuação pronta (77 GIFs restantes no retrato anterior). | relato da M, 2026-12-24 |

## 2. O que falta fechar — por urgência

### (a) Bloqueante para começar a fatia vertical / Marco 0–1

| # | Lacuna | Dono | Esforço | Tipo |
|---|---|---|---|---|
| A1 | **Revisar e mergear as PRs #10–#17** (análise, fichas+issue 8, ficha estética, hits×HP, validação do motor, especificações, dados além da fatia, conteúdo). Sem merge, a fonte única continua no cânone antigo e o Antigravity leria documento velho. Ordem sugerida: migração antes de promover dados além da fatia. | Autor (revisão/merge) + Amy (preparar ordem e resolver conflitos) | Pequeno (leitura guiada) | Decisão do autor |
| A2 | **Abrir a PR da migração CSV** — branch `retomada/migracao-csv-issue-4` e commit prontos; card de aprovação expirou. Título/corpo prontos em `pr-migracao-body.md`. | Autor aprova; Amy abre | Mínimo | Aprovação do autor |
| A3 | **Pacote objetivo de prompts em sequência para o Antigravity** — transformar especificações/dados/fichas em prompts numerados, curtos e executáveis (bootstrap → flipbook → texto/UI → spike → Alaric jogável → fases 1–10 → Guardião → playtest), cada um com entrada (arquivos do repo), saída esperada e critério de aceite. É o entregável central da divisão de trabalho e ainda não existe como pacote único. | Amy/agentes | Médio (1 rodada de agentes) | Trabalho nosso |
| A4 | **Assets da fatia acessíveis ao Antigravity**: GIFs/PNGs do Alaric, dos 7 lacaios da fatia e do Guardião + cenários 1–2 precisam estar onde ele consome (repo do motor ou caminho combinado). Hoje: 448 GIFs na conversa compartilhada, zero binários no Symphony-of-Blood, manifesto do repo divergente da contagem real. Inclui reconciliar o manifesto e nomear a imagem-mãe aprovada. | M + Amy (conferência arquivo a arquivo) | Médio | Trabalho nosso |
| A5 | **Aparelho Android de referência + piso Vulkan aceitável** — sem isso o spike mobile (Marco 0) não roda nem julga critério; Vulkan 1.3 obrigatório define piso alto. Não bloqueia flipbook/texto, bloqueia fechar o Marco 0. | Autor decide (pode delegar a escolha com recomendação) | Pequeno | Decisão do autor |
| A6 | **Grau de sangue/ferida em tela** (dano localizado) — mecanismo especificado; teto visual é decisão explicitamente do autor e afeta os 517 movimentos. Bloqueia produção em escala dos GIFs de dano, não o início do flipbook. | Autor | Pequeno | Decisão do autor |
| A7 | **Fontes licenciadas** (título gótico × leitura) — pacote de texto/UI usa placeholder pelo mesmo pipeline; fonte final antes da arte final de UI. | Autor aprova escolha; Amy pesquisa opções licenciadas | Pequeno | Decisão do autor + trabalho nosso |

### (b) Necessário antes de escalar além da fatia (Marco 3+)

| # | Lacuna | Dono | Esforço | Tipo |
|---|---|---|---|---|
| B1 | **Propostas narrativas da issue 8** — fusão fragmentos/auras/selo, destino de Drácula, cronologia das origens, papel de Calenor, entrada dos companheiros, Mary/Salem definitivos, origem da força de Alaric. Propostas prontas com recomendação (PR #11); sem decisão, diálogos/áudio/cenas além da fatia não fecham. | Autor decide; Amy aplica | Pequeno p/ decidir, médio p/ aplicar | Decisão do autor |
| B2 | **Desbloqueio e kits dos heróis 2–5** — quando cada um vira jogável, fase exata de apresentação, acampamento/menu de grupo; kits de 10 golpes hoje são proposta escalada do Alaric (DPS ±8%). | Autor (entrada) + Amy (kits/balanceamento) | Médio | Decisão + trabalho nosso |
| B3 | **Fraquezas por aura** — nenhuma ficha exige/premia aura específica; pendente em lacaios e chefões. Se entrar, muda fichas, dados e HUD. | Autor | Pequeno | Decisão do autor |
| B4 | **Level design detalhado além da fatia** — fases 11–151 existem em estrutura/ondas (proposta), falta desenho fino: geometria, kits modulares por cenário, checkpoints, curva por estágio, arenas de chefão. | Amy/agentes | Grande (por estágio) | Trabalho nosso |
| B5 | **Diálogos e localização completos** — só existem 41 chaves das fases 1–10 (a remapear nomes e depender da issue 8); faltam abertura, 11–151, UI/menus/HUD, bestiário, golpes/itens, glossário revisado. Estrutura de chaves já desenhada. | Amy/agentes (após B1) | Grande | Trabalho nosso |
| B6 | **Áudio completo** — plano no papel (temas por estágio/chefão, SFX, mixagem); nenhum arquivo existe. Faltam compor/produzir P0 da fatia (tema Estágio 1, Guardião, kit do Alaric, ambientes) e remapear IDs para nomes novos; confirmar no motor loops/camadas/vozes. | Amy/agentes + Antigravity (capacidades do motor) | Grande | Trabalho nosso |
| B7 | **Telas/UI completas** — HUD e menus da fatia especificados; faltam arte final e telas de loja, mapa/seleção de fases, runas/customização, controles, grupo/acampamento; 3 telas citadas não estão no repo. | Amy/agentes | Médio | Trabalho nosso |
| B8 | **Cenários 3–10** — pares nomeados nas fichas; faltam estrutura estática aprovada, textura viva, régua das trevas validada no GIF-piloto, manifesto de cenários e arenas de chefão. Cenários 1–2 entram na fatia (A4). | Amy/M | Médio-grande | Trabalho nosso |
| B9 | **Sistemas de progressão/economia** — mecanismo que entrega dano/HP da progressão (fragmentos, equipamento, nível), bolsa de poções, dificuldades, acessibilidade fina: razões calculadas, mecanismo é proposta. | Autor aprova sistema; Amy detalha | Médio | Decisão + trabalho nosso |
| B10 | **Pendências finas das fichas** — HP absoluto já resolvido pelo hits×HP; restam percentuais de dano reduzido, postura da Besta, limiar de fuga do Anjo, slow-mo 0,8 s/0,30× e hitstop (propostas calibradas), herói por luta tardia. Fecham em protótipo/playtest, não no papel. | Amy + playtest do autor | Pequeno-médio | Trabalho nosso + validação |

### (c) Pode andar em paralelo, sem travar o Antigravity

| # | Frente | Dono | Esforço |
|---|---|---|---|
| C1 | **Lacaios restantes dos GIFs** — 225−156 = 69 GIFs (Estágios 4–5), coordenados pelo manifesto para não duplicar geração. | M (produção) + Amy (fila/conferência) | Médio |
| C2 | **Revisão de incongruências dos GIFs** — critérios prontos; revisão censitária + segunda revisão amostral; 4 recortes transparentes prioritários (Fumaça-Tóxica, Lúcifer demônio, Diabrete de Lava, Demônio Maior). | Amy/agentes | Médio |
| C3 | **GIFs dos 10 cenários** (textura viva) após personagens, na ordem fixada pelo autor; estação de teste de movimentação (fluidez Shadow Hunter, gravidade Castlevania). | M/Amy | Médio |
| C4 | **Arte 4-por-imagem** — 76 sujeitos/21 folhas; sprites dark cartoon do zero (issue 9, Copilot rejeitado como referência). | Amy/M | Grande |
| C5 | **Limpeza documental** — corrigir `docs/02`/`docs/03` e prompts antigos com cânone velho, fundir dialeto `balanceamento.csv`, atualizar `andamento/`, IDs de recompensa/cenário. | Amy/agentes | Pequeno-médio |
| C6 | **Avaliação de feel do protótipo** pelo autor (velocidade/peso/dificuldade) — vira parâmetro oficial no playtest da fatia. | Autor | Pequeno |

## 3. Sequência objetiva recomendada de entrega ao Antigravity

Cada pacote: prompt curto e objetivo + arquivos de entrada no Symphony-of-Blood
+ critério de aceite verificável + ctest sem regressão. Nada de produção em
escala antes do portão da fatia vertical.

**Pacote 0 — Consolidação (Amy/autor, antes de enviar):** merge das PRs
#10–#17 na ordem combinada, abertura e merge da PR da migração, manifesto de
animação reconciliado, assets da fatia no caminho combinado. Saída: fonte
única no cânone novo.

**Marco 0 — Extensões do motor (Antigravity):**
1. Bootstrap + inventário de APIs reais (confirmar no código, registrar divergências).
2. Flipbook 2D (atlas+sidecar, conversor GIF/folha→atlas, dano localizado por região) — aceite: sprite à mão animado a 60 fps, 6 vértices/sprite.
3. Texto/UI/localização pt-BR (fonte-atlas com acentos, HUD/menus/diálogos, strings por chave, botões de toque ≥64 px) — aceite: menu + diálogo acentuados navegáveis sem mouse.
4. Spike mobile Android (critérios prévios: 60 fps/10 min, 3 toques, suspender/retomar 10×, save persiste) — depende de A5; se falhar, fatia não começa até o autor decidir o piso.

**Marco 1 — Combate jogável (Antigravity):** Alaric jogável (movimento
Castlevania, direcional, slots, Ultimate, poção, HUD) com flipbook e dados
CSV→JSON; playtest de feel com o autor e ajuste só de números.

**Marco 2 — Fatia vertical 1–10 (Antigravity + agentes):** fases completas
com ondas/checkpoints, Guardião 65/35% invocando Galho-Vivo, áudio P0, menus
e save. **Portão:** playtest aceito pelo autor. Sem portão, não há escala.

**Depois do portão:** Marco 3 (Estágio 1 completo e sistemas), Marco 4
(Estágios 2–5, heróis 2–5 conforme B1/B2), Marco 5 (Drácula/Lúcifer, port
mobile completo, builds e lançamento) — com os pacotes de design de cada
marco fechados aqui antes de cada entrega, no mesmo formato objetivo.
