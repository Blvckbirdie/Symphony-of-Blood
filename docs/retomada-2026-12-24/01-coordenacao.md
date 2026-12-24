# Blood Song — retomada: coordenação/integração (2026-12-24)

Auditoria dos clones locais `repos/symphony` (Blvckbirdie/Symphony-of-Blood) e
`repos/umbra` (Blvckbirdie/umbra25d), conferida contra o cânone travado:
Umbra25D v1.1.0 (ECS C++, nunca Godot/Unity), PC+mobile, arte gótica à mão,
151 fases, heróis Alaric/Roderick/Morgana/Calenor/Borin (Seraphina fora),
45 lacaios, 10 cenários, 16 chefões (Drácula 150, Lúcifer 151, duas formas),
fatia vertical 1–10 com Alaric. Clones e GitHub não foram alterados.
A M está no limite de uso: nenhum dono abaixo depende dela.

## (a) Estado real dos repositórios

### Symphony-of-Blood — 95 arquivos (não 68), 13.112 linhas

| Pasta | Arquivos | Conteúdo |
|---|---:|---|
| `docs/` | 27 | 01–05 (frentes), `decisoes.md`, `pendencias.md`, `historia.md`, `fichas-personagens.md`, `entrega-antigravity.md`, `estrutura-repositorios.md`, `animacao-combate.md`, `calculo-variacao-golpes.md`, `movimentacoes-gifs.md`; `docs/umbra25d/` 7 (00–06); `docs/agentes-m/` 6 |
| `ferramentas/` | 22 | 3 scripts (`csv_para_umbra.py`, `esquemas.py`, `validar_pacote.py`), 12 exemplos ok/quebrado, 6 saídas JSON, README |
| `prompts/` | 15 | 00-regras-globais + 00-bootstrap + 01–12 + README |
| `referencias-design/` | 8 | READMEs de animação/cenários/personagens/ui + ficha técnica (modelo) |
| `dados/` | 7 | README + 6 CSV: herois (5 linhas), inimigos (7), chefoes (2), fases (10), ataques (27), fase_ondas (3) |
| `agentes-design/` | 6 | 5 agentes de design + README |
| `animacao-lab/` | 5 | `animacao_lab.py`, 2 JSON de dados, teste, README |
| `andamento/` | 2 | README + `ANALISE-ANDAMENTO.md` |
| `analise/` | 1 | `O-QUE-FALTA-PARA-O-ANTIGRAVITY.md` |
| raiz | 2 | `README.md` (mestre), `.gitignore` |

Documentos-chave e seu estado: `README.md` e `docs/decisoes.md` estão
canônicos (151/16/45/10, nomes reais, Umbra25D, mapa único de lacaios da
fatia). `docs/entrega-antigravity.md` também está canônico e é hoje o
documento de entrega mais completo. `docs/fichas-personagens.md` traz os
45 lacaios e os 16 chefões nomeados por estágio. `andamento/` e `analise/`
descrevem um estado anterior ao clone atual (ver divergência D1).

### Umbra25D — 129 arquivos (não 121)

| Pasta | Arquivos |
|---|---:|
| `include/` | 31 (headers em `include/umbra/`: art, assets, audio, combat, core, ecs, editor, game, gameplay, jobs, math, mem, physics, platform, profiler, rhi, scene, scripting) |
| `src/` | 28 |
| `shaders/` | 21 |
| raiz | 11 (README, CHANGELOG, CMakeLists/Presets, CONTRIBUTING, SECURITY, LICENSE, configs) |
| `.github/` | 8 |
| `games/` | 8 — `games/umbra_descent/` (3 headers, 4 cpp, 1 teste; 5.177 linhas) |
| `docs/` | 6 (só imagens) |
| `assets/` | 5 |
| `apps/` | 4 |
| `cmake/` | 4 |
| `tests/`, `modules/`, `benchmarks/` | 1 cada |

Versão: `CHANGELOG.md` fecha em **[1.1.0] - 2026-12-23**, mas
`CMakeLists.txt:4` declara `VERSION 1.1.1` (sem entrada no changelog).
C++/headers somam ~41.456 linhas (não 38.204). README/CHANGELOG confirmam:
C++23 + Vulkan 1.3, ECS sparse-set, física 120 Hz, Combat2D/EnemyAI/
Camera25D, baker glTF 3D→2.5D, editor CLI, hot-reload C-ABI, HUD com fonte
bitmap 5×7, 7.625 checks. **Sem Android/iOS/toque** em README, CHANGELOG ou
CMake — a lacuna mobile continua inteira. Flipbook 2D não aparece como
subsistema (só baker/sprite sheets 3D→2.5D em `include/umbra/art/`).

**Novidade que muda o quadro:** já existe código de jogo no clone do motor —
`games/umbra_descent/` (CampaignData com 151 fases e 16 chefões, HunterCombat
com combo de 200+ hits e slow-mo "Shadow-Time", DarkCartoonRenderer, testes
próprios, ligado no `CMakeLists.txt:169-188`). Ou seja, o retorno do
Antigravity já chegou e está no repo do motor; `andamento/` ("código do
jogo ~0%, Marco 0 não executado") está desatualizado. Esse código ainda não
foi validado contra o cânone (issue 1) e diverge dele em nomes (D6).

## (b) Divergências contra o cânone (caminho:linha)

Classificação: **operacional** = está no caminho que o Antigravity/ferramentas
consomem e produz erro se usado como está; **histórica** = registrada como
supersedida, inofensiva se ninguém a usar como fonte.

### D1 — Contagens e estado desatualizados nos docs de status (operacional leve)
- `andamento/ANALISE-ANDAMENTO.md:4` — "68 arquivos, commit c3eaaee"; real: 95.
- `andamento/ANALISE-ANDAMENTO.md:26,40` e `README.md:124` — motor "121
  arquivos / 38.204 linhas"; real: 129 arquivos, ~41,5 mil linhas C++/headers.
- `andamento/ANALISE-ANDAMENTO.md` (resumo e "código do jogo ~0%") — ignora
  `games/umbra_descent/` já presente no motor.
- `umbra/CMakeLists.txt:4` — `VERSION 1.1.1` × cânone v1.1.0 e changelog sem
  1.1.1. Ou o cânone sobe para 1.1.1 (decisão do autor) ou o CMake volta.

### D2 — Prompts do Antigravity ainda com elenco antigo (operacional, grave)
Os 13 prompts são anteriores às fichas; `prompts/README.md:9-11` avisa, mas o
texto que o Antigravity cola continua errado: "Libras" aparece 32× em
`prompts/` (13 dos 15 arquivos), "7 inimigos" 7×, e "Alaric" só 1×.
Exemplos: `prompts/00-regras-globais.md:9` ("fases 1–10, Libras, 7 inimigos
do Estágio 1"), `prompts/06-inimigos-estagio-1.md:1,8` ("Os 7 inimigos"),
`prompts/02-dados-canonicos-csv.md:46,75`. Idem na fonte
`docs/umbra25d/02-prompts-antigravity-umbra25d.md:9,687,693` e no checklist
`docs/umbra25d/05-checklist-aceite-antigravity.md:136,222`. Risco real: o
retorno já veio com nomes inventados (D6), sintoma de prompt sem os nomes
canônicos.

### D3 — CSV canônicos com IDs antigos e resíduo Godot (operacional, grave)
- `dados/herois.csv:2-6` — ids `libras/principe/morgana/elfa/anao_guerreiro`,
  nomes "Libras/Príncipe/Elfa/Anão Guerreiro".
- `dados/inimigos.csv:2-8` — 7 lacaios antigos do Estágio 1 (Lobo de Raízes,
  Corvo do Pântano, Vulto da Floresta, Sapo Venenoso, Espírito da Névoa,
  Druida Corrompido, Ogro de Lama), todos com cena `res://...tscn`.
- `dados/chefoes.csv:2` — Guardião com `fraqueza=fogo`,
  `invocacao=lobo_de_raizes`, cena `.tscn`; só 2 chefões (faltam 14).
- `dados/ataques.csv:2-11` — ids `libras_*`; `dados/fases.csv`/`fase_ondas.csv`
  referenciam os inimigos antigos. `dados/README.md:8-9` reconhece o atraso.
- Totais: 288 ocorrências de Godot/GDScript/`.tscn`/`.tres` no repo (229 em
  `docs/`, 25 em `ferramentas/`, 21 em `prompts/`, 9 em `dados/`); 214 de
  Libras/libras. A maioria em `docs/` é histórica/mapa de migração; em
  `dados/`, `prompts/` e `ferramentas/` é operacional.

### D4 — Ferramentas travadas no cânone antigo (operacional)
- `ferramentas/esquemas.py:156-166` — `HEROIS_TRAVADOS` com ids antigos,
  `TOTAL_INIMIGOS_COMUNS = 35`, `INIMIGOS_POR_ESTAGIO = 7`.
- `ferramentas/validar_pacote.py:15-20,47,57,471-473` — modo "projeto Godot"
  exigindo `project.godot`, `export_presets.cfg`, `src/data/*.gd`,
  `scenes/main.tscn`; escopo completo "35 inimigos"; exige herói `libras`.
  Como está, o validador **reprova o cânone novo e aprova o antigo**.
- `ferramentas/exemplos/` e `exemplos-saida-ok/` (18 arquivos) carregam os
  IDs antigos (50 ocorrências de libras em `ferramentas/`).
- `animacao-lab/testes/test_animacao_lab.py:106` — usa `"libras"` como herói.

### D5 — Pendência já decidida continua aberta nos docs (operacional leve)
Calenor é elfa (mulher) de mundo paralelo — decidido e registrado em
`docs/fichas-personagens.md:12,163` e `docs/entrega-antigravity.md:342,583`.
Mas segue como pergunta em `README.md:44,177`, `docs/pendencias.md:13`,
`analise/O-QUE-FALTA-PARA-O-ANTIGRAVITY.md:33` e
`docs/umbra25d/06-reconciliacao-fichas.md:272` ("elfo/elfa arqueiro").
Seraphina: 5 ocorrências, todas corretas ("não entra") — sem divergência.
"150 fases reutilizam cenários" (`docs/fichas-personagens.md:159`,
`docs/entrega-antigravity.md:127`, `referencias-design/README.md:53`) é
ambíguo (151 no total; a 151 é arena final) — vale trocar por "as fases
1–150".

### D6 — Código do jogo no motor diverge em nomes e número (operacional, grave)
`umbra/games/umbra_descent/include/descent/CampaignData.hpp:49-64`: 151 fases
e 16 chefões certos, Drácula 150/Lúcifer 151 com 2 formas certos, humanos em
30/60/90/120 certos — mas os demais chefões têm nomes inventados em inglês
(BriarStalker 10, SwampHydra 20, MirageWraith 40, SandColossus 50,
AlphaGargoyle 70, TorchExecutioner 80, MagmaDemon 100, AshKnight 110) em vez
de Guardião da Floresta, Corpo Apodrecido do Pântano, Demônio da Miragem,
Serpente do Deserto, Gárgula Suprema, Cavaleiro Amaldiçoado, Guardião da
Lava e Demônio do Abismo. Nenhum dos 5 heróis aparece pelo nome no código
("hunter" genérico). E `games/umbra_descent/src/main.cpp:110,117` anuncia
"8 chefoes" no help, contra `kBossCount = 16` — resíduo do ditado "oito
chefes", que não muda o cânone.

### D7 — Histórico supersedido, manter como histórico (não operacional)
`docs/agentes-m/` (6 arquivos: Godot 4, 35 inimigos, Libras/Príncipe/Elfa/
Anão, `.tres` — ex. `03-validacao-qa-cruzado.md:16,36,187`),
`docs/umbra25d/00-05` em parte, e as menções a 150 fases/15 chefões/Soberano
das Trevas marcadas como supersedidas (`docs/decisoes.md:14`,
`docs/entrega-antigravity.md:538`). O README já manda valer `docs/umbra25d/`
+ docs 01–05 sobre `agentes-m/`; falta o mesmo aviso dentro da pasta.

## (c) Correções prontas para PR (texto exato)

PR 1 — prompts (Symphony): em `prompts/` e
`docs/umbra25d/02-prompts-antigravity-umbra25d.md`, trocar
`Libras` → `Alaric von Kreiger`, `7 inimigos do Estágio 1` →
`7 lacaios da fatia vertical (dos 9 do Estágio 1)`, título do prompt 06 →
`## Prompt 06 — Os 7 lacaios da fatia vertical sobre o EnemyAI`, e a lista de
inimigos pelo mapa único: fase 1 Galho-Vivo, 2 Sapo-Gigante Venenoso,
3 Névoa-Espectral, 4 Raiz-Subterrânea, 5 Inseto-Carne, 6 Espírito da Árvore
Morta, 7 Cascudo Apodrecido; Guardião invoca Galho-Vivo. Depois remover o
aviso de `prompts/README.md:9-11`.

PR 2 — dados (Symphony): `dados/herois.csv` ids/nomes →
`alaric_von_kreiger,Alaric von Kreiger` / `roderick_arthurion,Roderick
Arthurion` / `morgana_salem,Morgana Salem` / `calenor_silvanthir,Calenor
Silvanthir` / `borin_stonefist,Borin Stonefist`; `dados/inimigos.csv`
substituir as 7 linhas pelos 9 lacaios do Estágio 1 das fichas
(`galho_vivo, raiz_subterranea, musgo_corpo, nevoa_espectral,
sapo_gigante_venenoso, inseto_carne, cascudo_apodrecido, cobra_da_floresta,
espirito_da_arvore_morta`), coluna `cena` sem `res://`/`.tscn` (usar
`cenas/estagio1/<id>.uscene`); `dados/chefoes.csv:2` →
`fraqueza` vazia, `invocacao_inimigo_id=galho_vivo`, cena `.uscene`, e
completar os 16 chefões; `dados/ataques.csv` prefixo `libras_` → `alaric_`.

PR 3 — ferramentas (Symphony): `ferramentas/esquemas.py` →
`HEROIS_TRAVADOS = {"alaric_von_kreiger": "vermelha", "roderick_arthurion":
"azul", "morgana_salem": "roxa", "calenor_silvanthir": "verde",
"borin_stonefist": "amarela"}`, `TOTAL_INIMIGOS_COMUNS = 45`,
`INIMIGOS_POR_ESTAGIO = 9`; `validar_pacote.py` docstring →
`completo: 151 fases, 16 chefoes, 45 lacaios, 5 herois`, remover modo
`projeto` Godot (ou trocá-lo por checagem do repo do motor), `libras` →
`alaric_von_kreiger` em `:471-473`; regenerar `exemplos/` e
`exemplos-saida-ok/`; `animacao-lab/testes/test_animacao_lab.py:106`
`"libras"` → `"alaric_von_kreiger"`.

PR 4 — status e pendências (Symphony): `andamento/ANALISE-ANDAMENTO.md`
reescrever com 95/129 arquivos e o estado real (código em
`games/umbra_descent/` aguardando validação); `README.md:44` →
`Calenor Silvanthir (elfa arqueira de mundo paralelo)` e remover o item 4 de
`README.md:177` e `docs/pendencias.md:13`; "150 fases reutilizam" →
"as fases 1–150 reutilizam" nos 3 arquivos de D5; aviso de histórico no topo
de `docs/agentes-m/00-plano-agentes-m.md`: `> Histórico anterior às fichas e
à decisão Umbra25D. Onde divergir, valem docs/decisoes.md e docs/umbra25d/.`

PR 5 — motor (umbra25d, via Antigravity, após issue 1): renomear os 8
chefões de D6 para os nomes canônicos (ids em inglês podem ficar como
identificador interno se o nome exibido for o canônico — decisão de
coordenação: nome exibido canônico é obrigatório); `main.cpp:110,117`
`8 chefoes` → `16 chefoes`; decidir 1.1.0 × 1.1.1 e registrar no CHANGELOG.

## (d) Mapa issue → frente → dono → dependência

Donos sem a M: agentes da Amy por frente; Antigravity só constrói no motor;
Alexsandro decide cânone/escopo.

| # | Issue | Frente | Dono | Depende de |
|---|---|---|---|---|
| 1 | Validação da demo/retorno | Coordenação/QA | Coordenação (Amy) + QA | Nada — é o portão; valida `games/umbra_descent/` contra cânone e checklist de 57 itens |
| 2 | Ficha estética | Arte | Alexsandro entrega; Arte registra | Nada; bloqueia arte final (9) |
| 3 | Inventário flipbook/texto | Programação/motor | Programação (inventário no código) + Antigravity confirma | Nada; bloqueia 5 e 9 |
| 4 | Migração CSV | Dados/ferramentas | Dados (PRs 2–3 acima) | Nada; bloqueia 5 (dados que a fatia consome) |
| 5 | Fatia vertical 1–10 | Programação + Level | Antigravity constrói; Level/QA aceita | 1 (demo validada), 3 (flipbook/texto), 4 (CSV migrados), prompts corrigidos (PR 1) |
| 6 | Conteúdo/fichas (36 lacaios 2–5; chefões 100/110/130/140 novos, 80/90/120 revisão) | Conteúdo/Level | Level design | Nada para escrever; produção só após 5 aceita |
| 7 | Mobile | Programação/motor | Programação + Antigravity (spike Android) | 3 (inventário); port só após 5 |
| 8 | Narrativa (auras/fragmentos, destino de Drácula, época/geografia, Salem, entrada Calenor/Borin) | Narrativa | Alexsandro decide; Narrativa registra | Nada; bloqueia diálogos finais, não a fatia |
| 9 | Sprites (76 sujeitos/21 imagens; protótipos) | Arte/animação | Arte | 2 (ficha estética), 3 (formato flipbook do motor) |

Ordem de ataque: 1, 3 e 4 em paralelo já; PR 1 junto; 2 e 8 com o
Alexsandro; 5 só com 1+3+4 fechados; 6 e 9 produzem atrás da fatia; 7 spike
no Marco 0, port depois.

## (e) Riscos e bloqueios

1. **Retorno sem validação já virou código.** `games/umbra_descent/` entrou
   no motor com nomes fora do cânone e "8 chefões" no help — prova de que o
   fluxo prompt→construção rodou sem o portão da issue 1. Se escalar assim,
   o cânone se perde dentro do código. Mitigação: issue 1 antes de qualquer
   prompt novo; PR 5 como correção do retorno.
2. **Prompts e CSV são a fonte que o construtor consome e estão errados**
   (D2/D3/D4). O aviso no `prompts/README.md` não protege quem cola o prompt.
   Mitigação: PRs 1–3 antes da fatia vertical.
3. **Flipbook e texto não confirmados no motor** (issue 3): sem flipbook, a
   arte gótica à mão não tem pipeline; texto hoje é fonte bitmap 5×7 de HUD.
   É o risco técnico nº 1 da fatia.
4. **Mobile inteiro por fazer** (issue 7): motor Linux/Windows, sem
   Android/iOS/toque no código. PC+mobile é cânone; o spike precisa medir
   antes de prometer data.
5. **Versão do motor ambígua** (1.1.0 cânone/changelog × 1.1.1 CMake) e
   contagens dos docs defasadas (68/121 × 95/129): quem lê o status decide
   com foto velha. Mitigação: PR 4 e decisão de versão do autor.
6. **Operador do Antigravity e acesso ao repo do motor** seguem como
   pendência registrada (`docs/pendencias.md:9`); sem isso, PR 5 e a fatia
   não andam. E com a M no limite, toda a coordenação fica deste lado —
   os donos da tabela (d) já assumem isso.
7. **Escopo pós-fatia**: 36 fichas de lacaios, 4 chefões novos + 3 revisões,
   5 heróis jogáveis, arte de 76 sujeitos. Nada disso antes da fatia 1–10
   aceita — o portão continua valendo.
