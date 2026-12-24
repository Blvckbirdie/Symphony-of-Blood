# Blood Song — Retomada 02: Game Design / Sistemas

> Agente de game design/sistemas, 2026-12-24. Fontes lidas: clone
> `repos/symphony/` (`docs/`, `dados/*.csv`, `prompts/`, `ferramentas/`,
> `animacao-lab/`, `analise/`, `andamento/`), entregáveis locais
> `agentes/01–05` e `fichas-personagens-alexsandro.md` (documento do autor).
> Nenhum clone/GitHub foi alterado. Caminhos abaixo são relativos a
> `~/workspace/blood-song/repos/symphony/`, salvo indicação contrária.
>
> **Cânone aplicado:** Umbra25D v1.1.0 (Godot/Unity supersedidos), PC+mobile,
> arte gótica à mão, 151 fases / 5 estágios, heróis Alaric von Kreiger,
> Roderick Arthurion, Morgana Salem, Calenor Silvanthir, Borin Stonefist,
> 45 lacaios (9/estágio), 16 chefões (Drácula 150 e Lúcifer 151, duas formas
> cada), combate direcional, 4 slots (1–3 customizáveis, 4 Ultimate),
> poções via ação `potion`, janela de combo 1,6 s, combos 200–300 hits,
> slow-mo, fatia vertical fases 1–10 com Alaric. Fonte única:
> Symphony-of-Blood (`docs/decisoes.md`).

## Resumo executivo

O design da **fatia vertical está especificado e é executável** (combate,
ordem de ensino 1–10, números-base do Alaric, 7 lacaios + Guardião, HUD,
save/checkpoint, QA). O design do **jogo completo está nomeado, não
especificado**: faltam kits dos outros 4 heróis, fichas mecânicas de 38 dos
45 lacaios e de 15 dos 16 chefões, as fases 11–151, e os sistemas que ligam
tudo (customização real dos slots, troca de herói, progressão/economia,
dificuldades, escalonamento). Os CSVs em `dados/` ainda são do elenco
provisório (issue 4): 54 linhas de dados, todas anteriores às fichas.

O problema mais sério não é falta de número, é **sobreposição de nomes**:
a reconciliação trocou os nomes nos docs 02/03, mas manteve as mecânicas dos
inimigos antigos debaixo dos nomes novos, gerando criaturas híbridas que
contradizem as fichas do autor (detalhe em §b.1). Migrar CSV sem resolver
isso só cristaliza o híbrido em dado.

---

## (a) Inventário de sistemas e estado

Legenda: **Especificado** = regras + números + aceite, pronto p/ Antigravity;
**Parcial** = regra existe, falta número/ficha; **Proposta** = existe como
proposta marcada, aguarda autor/playtest; **Faltante** = citado ou implícito,
sem especificação; **Supersedido** = não usar.

| # | Sistema | Estado | Onde | Observação |
|---|---|---|---|---|
| 1 | Combate direcional (N-N-N, cima lançador, frente investida, baixo esmagamento) | **Especificado** (Alaric) | `docs/03` §5.1, `docs/02` §4.1, `prompts/04` | Dano/tempo dos 6 golpes-base + ordem de ensino fases 1–4 travados. Frame data fino (janela ativa, knockback, atordoamento) vazio no CSV — ver §b.5. |
| 2 | Contextos extras: pós-dash, pós-esquiva, pulando, caindo, double jump | **Proposta** | `animacao-lab/dados/matriz_golpes.json`, `docs/calculo-variacao-golpes.md`, `docs/entrega-antigravity.md` §6 | 14 contextos/herói × 5 = 70 golpes nomeados; nomes/assinaturas aguardam aprovação. Sem dano/tempo/cooldown próprios em CSV. |
| 3 | Combo: janela 1,6 s, contador, marcos 10/25/50/100, dano recebido corta janela ao meio | **Especificado** | `docs/03` §5.1 "Janela de combo", `docs/decisoes.md` | Valor reconciliado e travado. |
| 4 | Combo longo 200–300 hits: decay da janela (piso 0,45 s), anti-spam, cancelamentos | **Proposta** (simulador) | `docs/calculo-variacao-golpes.md`, `animacao-lab/` | Simulador sustenta 300 hits; decay/anti-spam **conflitam em espírito** com a janela fixa de 1,6 s do item 3 — decisão pendente (§b.6). |
| 5 | Aura (0–100): +3 básico, +4 direcional, +4/+8 ao derrotar, +2 ao apanhar, volta a 50 ao morrer | **Especificado** (Alaric) | `docs/03` §5.1, `dados/herois.csv:2` | Economia conferida em §b.7. O que a aura *é* na história: aberto (`docs/pendencias.md` item 6). |
| 6 | Slots 1–3 (6 s/0, 8 s/0, 10 s/15 aura) + Slot 4 Ultimate (100) | **Especificado** (kit fixo do Alaric) | `docs/03` §5.1, `dados/ataques.csv:8-11` | Custos travados. |
| 7 | **Customização** dos slots 1–3 (trocar habilidade equipada) | **Faltante** | Citado: `docs/03:21`, `docs/entrega-antigravity.md:269`, tela `slot_preparation` em `docs/02` §3.5 | Não existe pool de habilidades alternativas, regra de desbloqueio, custo de troca nem onde troca. Hoje "customizável" é só o nome da tela; o kit é fixo. Ver §d.1. |
| 8 | Poções: cura menor +35 HP/0,7 s interrompível, purificação, cura maior, bolsa, reposição em checkpoint (mín. 2 no chefão) | **Parcial** | `docs/03` §5.1 e fases, `prompts/07`, `prompts/12` (`potion_used`) | Falta: ação `potion` na tabela de entrada (`docs/02` §5 não a lista), tamanhos de bolsa, valores da cura maior/purificação menor, origem (drop/compra), teto por tipo. Ver §d.2. |
| 9 | Movimento: corrida 5,2 m/s, pulo 2,4 m/ápice 0,38 s, esquiva 3,2 m/0,28 s (i-frames 0,22 s, cooldown 0,65 s), gravidade Castlevania do motor | **Especificado** (Alaric) | `docs/03` §5.1, `animacao-lab/dados/movimento.json` | Variação por herói (Borin pesado etc.) é **proposta** no `movimento.json`. Dash ≠ esquiva/backdash: os docs usam os três termos sem fechar se são 1 ou 2 ações (§d.3). |
| 10 | Slow-mo | **Parcial** | `docs/entrega-antigravity.md:273,504`, `docs/calculo-variacao-golpes.md:49` | Pedido para a demo, calibragem proposta. Sem gatilho, fator, duração, custo ou interação com combo/aura especificados. Ver §d.4. |
| 11 | Hitstop / dano localizado (ferida por força/ângulo/ponto) | **Proposta** (modelo no lab) | `docs/entrega-antigravity.md` §6, `docs/animacao-combate.md` | Nível de sangue em tela é decisão do autor em aberto. Sem ligação com HP/knockback do CSV. |
| 12 | Heróis 2–5 jogáveis (kits, números, slots, Ultimates) | **Faltante** | `dados/herois.csv:3-6` (pendente, sem números), fichas de estilo em `docs/fichas-personagens.md` | Só aura/arma/estilo. Nenhum golpe, HP, velocidade ou Ultimate definidos. Matriz do lab nomeia golpes, sem números. |
| 13 | Troca de herói / seleção / desbloqueio por estágio | **Faltante** | Marco E-02/P-03 em `docs/01`; pergunta aberta em `docs/pendencias.md` item 5 | Não se sabe quando cada herói entra, se troca é em fase, no mapa ou por campanha separada. Bloqueia progressão e balanceamento dos estágios 2–5. |
| 14 | Lacaios: arquétipos e IA (patrulha/perseguição/ataque/recuperação/atordoado/morto), telegrafia ≥0,45 s (pesado ≥0,75 s), teto de ativos, peso de pressão | **Especificado** (regras) | `docs/02` §4.2, `docs/03` §2 e §5.2 | Os "7 arquétipos" são do elenco antigo; com 9 lacaios/estágio, 2 papéis por estágio não têm arquétipo (§b.4). |
| 15 | Fichas mecânicas dos lacaios | **Parcial**: 7 da fatia com números herdados; **38 faltantes** | `dados/inimigos.csv` (7 linhas), `docs/fichas-personagens.md` (45 nomes+traço) | Musgo-Corpo e Cobra da Floresta (fases 11–30) + 36 dos estágios 2–5: só nome e traço de uma linha. |
| 16 | Chefões: máquina de fases por limiar, invocação limitada, janela de vulnerabilidade | **Especificado** (mecanismo + Guardião) | `docs/02` §4.3, `docs/03` §5.3 | Guardião completo (650 HP, 65/35%, invocação só fase B ≤2/≤4). |
| 17 | Fichas dos outros 15 chefões | **Faltante** | `dados/chefoes.csv` (só Guardião + Lúcifer pendente) | 100/110/130/140 precisam ficha nova; 80/90/120 revisão (`docs/umbra25d/06` §3.2). Drácula 150 e Lúcifer 151: só "duas formas, transição 50%". Sem HP, golpes ou limiares. |
| 18 | Fases 1–10: objetivo, trechos, ondas, checkpoints, recompensa, duração alvo | **Especificado** | `docs/03` §3, `dados/fases.csv` | Com as divergências de nome/total de §b.1–b.3. Ondas em CSV só da fase 1. |
| 19 | Fases 11–151 | **Faltante** | Estrutura em `docs/01` marcos E/P/L | Nenhuma ficha, onda, recompensa ou curva. 141 fases por desenhar; cenários são 10 kits reutilizados com variação de luz/trevas (regra existe, dado não: falta `cenario_id` em `fases.csv`). |
| 20 | Progressão: XP/nível, equipamentos, fragmentos da Blood Song, desbloqueios | **Faltante** | Lacuna L-06 em `docs/agentes-m/03-validacao-qa-cruzado.md:207`; recompensas soltas em `docs/03` §3 | Recompensas por fase (fragmento de aura, lore, bolsa) não têm sistema que as consuma. Layouts de loja/runas existem como imagem (`docs/entrega-antigravity.md:393-395`) sem sistema por trás. |
| 21 | Economia/loja/runas | **Faltante** | Idem acima; `docs/entrega-antigravity.md:474` | Moeda, preços, fonte e sumidouro: nada. Decisão do autor se o jogo tem loja/runas ou se os layouts são descartados. |
| 22 | Dificuldades Normal/Pesadelo | **Parcial** | `docs/03` §4 (regras qualitativas), marco E-03 | "Mais agressividade/simultaneidade/dano moderado, não só HP" — sem multiplicadores nem o que muda por sistema. |
| 23 | Save/checkpoint/morte: save versionado, escrita atômica, checkpoint de sessão, aura volta a 50 | **Especificado** | `docs/02` §6.3, `prompts/07` | Formato real depende do `.usave` do motor (prompt 00). |
| 24 | HUD/menus/fluxo: vida, aura, slots c/ recarga, combo, barra de chefão c/ limiares, mapa, pausa, configurações | **Especificado** (fatia) | `docs/02` §6, `prompts/05`, `prompts/11` | HUD de poções e de troca de herói não especificados; texto/fonte do motor é lacuna bloqueante conhecida. |
| 25 | Entrada unificada PC+mobile (ações semânticas, remapeamento, toque configurável) | **Especificado** (design) / motor sem mobile | `docs/02` §5, `docs/umbra25d/04-lacuna-mobile.md` | Falta ação `potion` (e `dash`, se existir) na tabela; spike Android no Marco 0. |
| 26 | Acessibilidade/localização | **Parcial** | `docs/05` §Acessibilidade, `docs/02` §6.2 | Redução de flashes, tamanho de botão; sem lista fechada de opções nem idiomas. |
| 27 | Áudio: temas por estágio/chefão, SFX de telegrafia, mixagem | **Parcial** | `docs/05` plano de áudio, `prompts/10` | Lista de SFX existe; sinais sonoros ainda nomeiam o elenco antigo em parte dos docs. |
| 28 | QA/playtest/telemetria local | **Especificado** (fatia) | `docs/03` §6–7, `prompts/12` | Roteiro, métricas, eventos mínimos e aceite da fatia fechados. |
| 29 | Dados: CSV → JSON do motor + validador | **Parcial** | `ferramentas/csv_para_umbra.py`, `validar_pacote.py`, `esquemas.py` | Ferramentas testadas, mas esquemas/validador ainda travam o elenco antigo (§b.5) e há dois dialetos de CSV por fundir (`docs/pendencias.md`). |
| 30 | Prompts Antigravity 00–12 | **Especificado, desatualizado nos nomes** | `prompts/` (13 arquivos) | Anteriores às fichas: "Libras", Lobos/Corvos etc. (`prompts/README.md` avisa). Não enviar sem a migração de §c. |

**Contagem:** 30 sistemas inventariados — 9 especificados (todos da fatia
vertical), 8 parciais, 4 propostas, 9 faltantes. Tudo que é especificado é
fatia vertical; tudo que é jogo completo está parcial ou faltante.

---

## (b) Divergências (caminho/linha)

### b.1 — Nomes novos sobre mecânicas antigas no doc 03 (a mais grave)

A reconciliação substituiu nomes, não redesenhou os inimigos. Resultado:
criaturas que contradizem as fichas do autor (`docs/fichas-personagens.md`).

| Lacaio (ficha do autor) | O que o doc 03 manda ele fazer | Origem real |
|---|---|---|
| Sapo-Gigante Venenoso — "salta e cospe veneno" | "Voo curto 3,0 m/s", projétil 7, **bicada 6** (`docs/03:359`); na fase 2 vira "Raiz-Subterrânea-Gigante pousado em galho… aguardar o corvo descer" (`docs/03:103,105,124,126,167,251`) | Corvo do Pântano |
| Raiz-Subterrânea — "surge do solo para agarrar os pés" | "infla, pisca e salta… explode e deixa poça venenosa" (`docs/03:145-150`), salto 6/explosão 12/veneno 3/s (`docs/03:363`) | Sapo Venenoso explosivo |
| Inseto-Carne — "enxame pequeno que ataca em grupo" | "controlador, reduz visão e velocidade em área" (`docs/03:32`), zona de névoa 5 s, lentidão 30% | Espírito da Névoa |
| Espírito da Árvore Morta — "alma aprisionada em árvore retorcida" | Nome corrompido para **"Inseto-Carne da Árvore Morta"** (`docs/03:34,176,180,364`; também `docs/02:738`), cura aliada 18 + raiz que prende 0,8 s | Druida Corrompido |
| Névoa-Espectral — "quase invisível, ataca de surpresa" | Passagem rápida 7,0 m/s marcando linha, vulnerável 1,2 s | Vulto da Floresta (compatível por acaso) |
| Cascudo Apodrecido — "casca grossa, golpe de impacto" | Tanque 110 HP, pancada 16, onda de lama 12, conta 2 vagas | Ogro de Lama (compatível, "lama" é resíduo) |
| Galho-Vivo — "golpes rápidos de ramo" | Corpo a corpo 32 HP, golpe 8/investida 10, "estala antes de investir" | Lobo de Raízes (compatível) |

`docs/umbra25d/06-reconciliacao-fichas.md` §2.1 já tinha o mapa correto por
papel herdado e avisava: "Traços novos (prisão da raiz, enxame, suporte do
Espírito) precisam de ficha mecânica própria no 03 antes de virarem dado."
Isso não foi feito; em vez disso o doc 03 foi renomeado por busca-e-troca
(inclusive gerando "Raiz-Subterrânea-Gigante", que não existe em ficha
nenhuma, e o resumo final `docs/03:554` ensinando a fase 2 com ela).

**Consequência para a migração:** os números herdados (HP/dano/cooldown)
podem ficar como ponto de partida por papel, mas as **mecânicas** de
Sapo (bicada/voo), Raiz (explosão/poça), Inseto-Carne (névoa/lentidão) e
Espírito (cura de druida) precisam ser reescritas a partir do traço da
ficha antes de virarem linha de CSV definitiva — senão o Antigravity
implementa o híbrido.

### b.2 — Contagem de lacaios da fatia: 7 ou 9?

- Mapa único travado (`docs/decisoes.md`, 2026-12-24): 7 estreiam nas fases
  1–7, Musgo-Corpo e Cobra da Floresta nas fases 11–30.
- Mas `docs/02:31` diz "os 9 lacaios do estágio" na fatia, `docs/02:733`
  intitula "os 9 lacaios" e lista 7 nomes (um corrompido), `docs/03:11`
  idem, `docs/03:494,509` cobra os nove no aceite, e o marco V-02
  (`docs/01:126`) pede "9 lacaios comuns do Estágio 1 com IA" na fatia.
- `prompts/06` pede 7 (elenco antigo). `docs/04` §3.2 lista 7 tipos.

Vale o mapa único (7+2); docs 01/02/03 precisam corrigir o aceite, ou a
fatia nasce cobrando 2 inimigos que o ensino não apresenta.

### b.3 — Totais e durações das fases 1–10 não fecham

- `dados/fases.csv` notas admitem: fase 2 "ondas dos trechos nao fecham o
  total", fase 5 "trechos somam 5 Espíritos; total diz 4", fase 6 "trechos
  somam 4 Druidas; total diz 3", fase 8 "trechos somam 9 Lobos; total diz
  7". Conferindo o doc 03 atual, os totais por fase (6, 9, 8, 11, 14, 13,
  13, 18, 18) batem com `fases.csv` — ou seja, as notas do CSV estão
  desatualizadas em relação ao doc 03, ou os trechos foram ajustados sem
  atualizar a nota. Na migração, recalcular e apagar a nota ou corrigir o
  trecho; não carregar a dúvida.
- Soma dos tempos de trecho do doc 03 × duração alvo: fase 6 soma 310 s
  para alvo 240 s (`fases.csv:7`); fase 7 soma 310 s para alvo 240–300 s;
  fase 9 soma 330 s para alvo 300 s; fase 2 soma 215 s sem contar segredo
  nem saída, para alvo 180–240 s. Ou os trechos são teto (jogador rápido)
  ou o alvo de 3–5 min estoura nas fases 6/7/9. Declarar qual dos dois é
  normativo antes do playtest, senão a telemetria não tem régua.
- Princípio de pressão: "no fim da fatia, no máximo 5 ativos"
  (`docs/03` §2 item 4) × tabela da curva com máximo 4 em todas as fases
  (`docs/03` §4) × `MAX_ATIVOS_TETO = 5` em `ferramentas/esquemas.py`.
  Fechar: teto da fatia = 4, teto do jogo = 5 (proposta em §d).

### b.4 — Arquétipos: 7 papéis para 9 lacaios

`docs/02:206,302` e `ferramentas/esquemas.py` (`ARQUETIPOS`, 7 valores:
melee/ranged/fast/tank/controller/explosive/support) assumem 1 papel por
lacaio do elenco antigo. Com 9 por estágio, ou dois lacaios dividem papel
com variação, ou nascem papéis novos (enxame, emboscada, agarrador).
Sem essa decisão, `inimigos.csv` migrado não tem valor válido de
`arquetipo` para Musgo-Corpo, Cobra, Inseto-Carne (enxame) e
Raiz-Subterrânea (agarrador).

### b.5 — CSVs e ferramentas ainda no elenco provisório (issue 4)

Verificado linha a linha (§c traz o mapa completo):

- `dados/herois.csv:2-6` — `libras/principe/morgana/elfa/anao_guerreiro`;
  nota da linha 2 ainda trata combo 1,6 s × 1,2 s como "divergencia a
  decidir" (já decidido: 1,6 s, `docs/decisoes.md`).
- `dados/inimigos.csv:2-8` — 7 lacaios antigos, cenas
  `res://scenes/enemies/estagio1/*.tscn` (Godot), `alcance_percepcao_m` e
  `telegrafia_s` vazios em todas as linhas.
- `dados/ataques.csv:2-28` — 27 ataques com dono antigo; 309 de 648 células
  vazias (janela ativa, knockback, atordoamento, VFX/SFX praticamente
  todos vazios); status "completo" em todas as linhas apesar disso.
- `dados/chefoes.csv:2` — Guardião com `fraqueza=fogo` (removida: "sem
  fraqueza a fogo na fatia", `docs/02:768`), invocação `lobo_de_raizes`,
  cena `.tscn`, nota citando divergência 0,67/0,33 e "Vultos acima de 50%"
  já resolvida (65/35%, Galho-Vivo só na fase B).
- `dados/fases.csv:2-11` — `novidade_inimigo_id` antigo, títulos antigos
  ("Asas sobre o Brejo", "O Vulto entre as Árvores", "O Druida
  Corrompido"), recompensas em texto livre sem ID de item.
- `dados/fase_ondas.csv:2-4` — só fase 1 (3 linhas); fases 2–10 sem ondas
  em dado (`ondas_status=parcial` em 9 das 10 fases).
- `ferramentas/esquemas.py:156-166` — `HEROIS_TRAVADOS` com IDs antigos,
  `TOTAL_INIMIGOS_COMUNS = 35`, `INIMIGOS_POR_ESTAGIO = 7`;
  `validar_pacote.py:20,471-487` cobra 35 inimigos e herói `libras`
  completo. Migrar CSV sem migrar o validador = validador reprova o certo.
- `ferramentas/exemplos/ok|quebrado/` e `exemplos-saida-ok/` são cópias do
  elenco antigo; regenerar após a migração (`docs/umbra25d/06` §1.2).
- Dois dialetos de CSV (canônico `esquemas.py` × pacote compartilhado com
  `balanceamento.csv`) ainda por fundir (`docs/pendencias.md`,
  `dados/README.md`). O `balanceamento.csv` citado nos prompts não existe
  em `dados/` — `prompts/02` lista 5 CSVs incluindo ele; o clone tem 6
  arquivos sem ele (tem `ataques.csv` e `fase_ondas.csv` no lugar).

### b.6 — Janela de combo fixa × decay/anti-spam

Doc 03: janela fixa de 1,6 s renovada a cada acerto, marcos até 100 hits.
Lab/cálculo: janela decai até 0,45–0,90 s em combos de 200–300 e repetir
golpe encolhe a janela. São dois sistemas diferentes com o mesmo nome.
Para 200–300 hits serem meta, algum decay/anti-spam provavelmente entra —
mas isso muda a sensação travada da fatia. Decisão do autor + playtest;
até lá, fatia implementa 1,6 s fixo e o decay fica marcado proposta
(não misturar os dois no mesmo prompt).

### b.7 — Coerência dos números (conferido)

Pontos que fecham:

- TTK da fatia: N-N-N soma 28 de dano; Galho 32 HP ≈ 4 hits, Névoa 28 =
  1 ciclo, Cascudo 110 ≈ 4 ciclos, Espírito 56 = 2 ciclos. Curva legível,
  sem inflação — coerente com `docs/03` §4.
- Guardião 650 HP ≈ 65 hits médios (~10 dano) ou ~23 ciclos N-N-N;
  com slots/Ultimate (60 = 9,2% da barra) e janelas de 1,4–1,8 s, a luta
  de 2–3,5 min prometida é plausível, mas depende de uptime real —
  validar em playtest, não em planilha.
- Dano recebido: Alaric 100 HP aguenta ~12 golpes de Galho (8) ou ~6 do
  Guardião (16); poção menor +35 ≈ 4 golpes comuns. Justo para a fatia.

Pontos que tensionam:

- **Economia de aura × Ultimate:** encher 100 exige ~33 hits básicos
  (+3) ou 11 ciclos N-N-N completos (+9), descontado o Slot 3 (−15).
  Fases têm 6–18 inimigos; na fase 8 (estreia do Ultimate) o tutorial
  começa com barra cheia, mas em jogo normal o Ultimate sai talvez
  1×/fase nas fases 8–9. Se a intenção é Ultimate como clímax raro, ok;
  se é ferramenta de combo longo, a geração está baixa. Declarar a
  intenção (§d.5).
- **Combo 200–300 × HP dos inimigos:** um inimigo comum morre em 2–11
  hits; 200 hits exigem ~20–40 inimigos encadeados sem pausa >1,6 s,
  mas as arenas têm teto de 4 ativos e ondas separadas por travessia.
  Na fatia vertical, combo de 200 é **impossível por construção** —
  a meta só faz sentido com arenas densas/invocações dos estágios
  seguintes ou modo específico. Não cobrar 200 hits no aceite da fatia;
  cobrar sustentação e variação (o que o simulador já prova).
- **Esquiva:** cooldown 0,65 s com i-frames 0,22 s permite esquivar a
  cada ~0,93 s; contra telegrafias de 0,45–0,80 s é generoso, mas é o
  que torna o mobile justo. Manter e medir spam em playtest.
- **Slot 1/2 sem custo de aura** (só cooldown) competem com o kit básico:
  Corte Giratório 16 em área a cada 6 s tende a virar botão padrão.
  Aceitável na fatia (ensina slot), rever quando houver pool de
  customização.
- Datas dos cabeçalhos dos docs 01–05 dizem fichas/Umbra25D em
  2026-12-23; foram 2026-12-24 (`docs/pendencias.md`). Cosmético, mas
  confunde precedência de fonte.

### b.8 — Resíduos de Godot e nomes antigos fora dos CSVs

- `docs/02` é "reconciliado", mas o corpo ainda é GDScript: `.gd`,
  `@export`, `PackedScene`, `user://save_1.json`, pastas `libras/`,
  `principe/`, `elfa/`, `anao_guerreiro/` (`docs/02:55-59`), e textos
  corrompidos pela troca mecânica ("librasdados do motor",
  `docs/02:81,718`; "serviço do motor/input_service.gd"). A nota de
  migração (`docs/02:7`) manda traduzir — mas quem lê rápido copia o
  código. Na retomada, ou reescreve o §8 em termos ECS ou marca o doc
  inteiro como referência histórica e promove os prompts como fonte.
- `prompts/00-regras-globais.md:9,89`, `prompts/03` inteiro ("Libras
  jogável", ID `03-libras_movimento`), `prompts/02` (Guardião invoca
  "Lobos"), `prompts/06` (7 inimigos antigos), `prompts/08` (totais com
  Lobos/Corvos/Vultos), `prompts/09` (invocação de Lobos), `prompts/11`
  (seleção Libras/Príncipe). O `prompts/README.md` avisa, mas prompt com
  divergência conhecida não deve ser enviado (regra do próprio pacote).
- Entregáveis locais `agentes/01–05` são a versão **pré-Umbra25D**
  (02 é "Programação Godot"); valem como histórico. A fonte é o clone.
- `docs/agentes-m/` e `docs/umbra25d/00–05` são anteriores às fichas
  (Lobos, Libras/Príncipe como pendência); `docs/umbra25d/06` é a
  reconciliação que vale.

---

## (c) Plano de migração dos CSVs para os nomes reais (issue 4)

### c.0 Regras da migração

1. **IDs novos em snake_case sem acento**, estáveis e curtos o bastante
   para prefixo de ataque. Decisão a fechar antes de executar: ID de
   herói completo (`alaric_von_kreiger`, proposto em `docs/umbra25d/06`
   §1.1) × curto (`alaric`, usado em `animacao-lab/`). **Recomendação
   (proposta):** curto para herói (`alaric`, `roderick`, `morgana`,
   `calenor`, `borin`) com `nome_exibicao` completo — prefixo de ataque,
   pasta e cena ficam legíveis, e o lab já usa assim. Se o autor preferir
   completo, trocar só esta tabela; o resto do plano não muda.
2. Números herdados entram como **ponto de partida**, marcados na coluna
   `nota` como "herdado do papel X, validar em playtest" — não viram
   cânone por terem sido migrados.
3. Mecânica segue a **ficha do autor**, não o papel antigo (§b.1): onde o
   traço novo não tem mecânica (enxame, agarrar pés, suporte do Espírito),
   a linha nasce `status=parcial` com a mecânica proposta em §d.6, não
   `completo` com a mecânica do antecessor.
4. Apagar referências `.tscn`/`res://`: coluna `cena` vira caminho
   `.uscene` proposto ou fica vazia até o prompt 00 confirmar a sintaxe —
   **proposta:** vazia + nota, para não inventar caminho de motor.
5. Migrar junto: `ferramentas/esquemas.py` (heróis travados, 45/9),
   `validar_pacote.py`, exemplos ok/quebrado, JSONs de saída, e fundir o
   dialeto `balanceamento.csv` (decidir: ele morre e `ataques.csv` +
   `herois.csv` são a fonte; prompts que o citam são corrigidos).
6. Tabela de aliases antigo→novo no pipeline: validador **aponta**
   referência velha em vez de quebrar em silêncio (`docs/umbra25d/06` §1.2).
7. Ordem de execução: heróis → inimigos → ataques → chefões → fases →
   ondas → ferramentas/exemplos → prompts 02/03/06/08/09/11. Validador
   verde a cada arquivo; nenhum número muda de valor nesta migração
   (mudança de balanceamento é commit separado, pós-playtest).

### c.1 `dados/herois.csv` (5 linhas)

| ID antigo | ID novo (proposta) | Nome exibição novo | Aura | Status |
|---|---|---|---|---|
| `libras` | `alaric` | Alaric von Kreiger | vermelha | completo (números atuais) |
| `principe` | `roderick` | Roderick Arthurion | azul | pendente |
| `morgana` | `morgana` | Morgana Salem | roxa (densa) | pendente |
| `elfa` | `calenor` | Calenor Silvanthir | verde | pendente |
| `anao_guerreiro` | `borin` | Borin Stonefist | amarela | pendente |

Acrescentar colunas `origem`, `arma`, `estilo` (das fichas) ou documento
ligado; apagar a nota da divergência 1,2 s; `jogavel_fatia_vertical=true`
só no Alaric (já está).

### c.2 `dados/inimigos.csv` (7 → 9 do Estágio 1; +36 pendentes)

Mapa por **papel herdado na ordem de ensino** (mapa único travado), com a
mecânica a reescrever onde indicado:

| ID antigo (fase) | ID novo | Nome novo | Fase | Números herdados | Mecânica |
|---|---|---|---|---|---|
| `lobo_de_raizes` (1) | `galho_vivo` | Galho-Vivo | 1 | HP 32 (tutorial 24), vel. 3,4, cd 1,4, aura +4 | manter (golpes de ramo) |
| `corvo_do_pantano` (2) | `sapo_gigante_venenoso` | Sapo-Gigante Venenoso | 2 | HP 24, cd 2,2, aura +4 | **reescrever**: salta e cospe veneno; apagar voo/bicada |
| `vulto_da_floresta` (3) | `nevoa_espectral` | Névoa-Espectral | 3 | HP 28, rajada 7,0, cd 2,6, aura +5 | manter passagem/surpresa |
| `sapo_venenoso` (4) | `raiz_subterranea` | Raiz-Subterrânea | 4 | HP 20, cd 2,0, aura +4 | **reescrever**: surge do solo, agarra pés; apagar salto/explosão/poça |
| `espirito_da_nevoa` (5) | `inseto_carne` | Inseto-Carne | 5 | aura +6 (HP 40 não serve p/ enxame) | **reescrever**: enxame em grupo; HP/dano por inseto a definir (§d.6) |
| `druida_corrompido` (6) | `espirito_da_arvore_morta` | Espírito da Árvore Morta | 6 | HP 56, vel. 2,2, aura +8 | **definir suporte** (fortalecer/prender, não necessariamente curar) |
| `ogro_de_lama` (7) | `cascudo_apodrecido` | Cascudo Apodrecido | 7 | HP 110, vel. 1,6, cd 2,8, aura +8, peso 2 | manter tanque; renomear "onda de lama" |
| — (novo) | `musgo_corpo` | Musgo-Corpo | 11–13 (proposta) | pendente | lento/resistente (ficha) |
| — (novo) | `cobra_da_floresta` | Cobra da Floresta | 14–16 (proposta) | pendente | emboscada entre raízes (ficha) |

Estágios 2–5: criar as 36 linhas como `status=pendente` só com
id/nome/estágio (nomes das fichas), sem inventar número:

- **E2:** `ilusao_desfeita`, `areia_viva`, `esqueleto_do_deserto`,
  `vento_cortante`, `escorpiao_gigante`, `estatua_acordada`,
  `miragem_falsa`, `serpente_de_areia`, `guardiao_das_ruinas`
- **E3:** `cavaleiro_de_pedra`, `fantasma_do_corredor`,
  `servo_amaldicoado`, `gargula_viva`, `sombra_do_castelo`,
  `soldado_corrompido`, `tocha_viva`, `escudeiro_de_ferro`,
  `eco_do_castelo`
- **E4:** `diabrete_de_lava`, `rocha_vulcanica_viva`, `demonio_menor`,
  `fumaca_toxica`, `criatura_de_lava`, `esqueleto_de_fogo`,
  `sussurro_do_abismo`, `golem_de_cinzas`, `veu_de_fumaca`
- **E5:** `sombra_primordial`, `corrupcao_viva`, `guardiao_do_nucleo`,
  `espirito_caido`, `criatura_do_vazio`, `demonio_maior`,
  `fragmento_do_mal`, `alma_torturada`, `criatura_da_ruina`

Preencher `alcance_percepcao_m` e `telegrafia_s` dos 7 da fatia (hoje
vazios) a partir das regras do doc 03 (telegrafia ≥0,45 s; pesados
≥0,75 s) — valores por inimigo são proposta de balanceamento, marcar
como tal. Resolver `arquetipo` dos papéis novos (§b.4) antes de fechar
o esquema.

### c.3 `dados/ataques.csv` (27 linhas)

Herói (10): prefixo `libras_` → `alaric_`, `dono_id` → `alaric`; nomes
de exibição podem ganhar os nomes singulares do lab **se o autor aprovar**
(hoje: Neutro 1/2/3, Lançador, Investida, Esmagamento, Corte Giratório,
Investida Aprimorada, Projétil Vermelho, Ultimate de Aura Vermelha —
manter até aprovação).

| ID antigo | ID novo | Destino |
|---|---|---|
| `libras_neutro_1/2/3` | `alaric_neutro_1/2/3` | manter números |
| `libras_cima_lancador` | `alaric_cima_lancador` | manter |
| `libras_frente_investida` | `alaric_frente_investida` | manter |
| `libras_baixo_esmagamento` | `alaric_baixo_esmagamento` | manter |
| `libras_slot_1_corte_giratorio` | `alaric_slot_1_corte_giratorio` | manter |
| `libras_slot_2_investida_aprimorada` | `alaric_slot_2_investida_aprimorada` | manter |
| `libras_slot_3_projetil_vermelho` | `alaric_slot_3_projetil_vermelho` | manter |
| `libras_slot_4_ultimate` | `alaric_slot_4_ultimate` | manter |

Inimigos/chefão (17): dono novo + mecânica revisada onde §b.1 manda:

| ID antigo | ID novo | Destino |
|---|---|---|
| `lobo_mordida`, `lobo_investida` | `galho_vivo_golpe_de_ramo`, `galho_vivo_investida` | manter dano 8/10; nota "rosna" → "estala" |
| `corvo_projetil`, `corvo_bicada` | `sapo_cuspe_venenoso`, — | projétil vira cuspe de veneno (dano 7 herdado); **bicada morre** (sapo não bica nem voa); salto de reposicionamento é movimento, não ataque, ou vira ataque novo proposto |
| `vulto_passagem` | `nevoa_espectral_passagem` | manter dano 9 |
| `ogro_pancada`, `ogro_onda_de_lama` | `cascudo_pancada`, `cascudo_impacto_de_casca` | manter 16/12; "lama" sai do nome |
| `espirito_pulso` | — | **morre** (pulso de névoa/lentidão era do Espírito da Névoa); Inseto-Carne ganha ataque de enxame novo, proposto em §d.6 |
| `sapo_salto`, `sapo_explosao`, `sapo_veneno` | — | **morrem** (eram do sapo explosivo); Raiz-Subterrânea ganha `raiz_agarrar` proposto em §d.6 |
| `druida_raiz`, `druida_cura` | `espirito_raizes`, `espirito_suporte` (proposta) | prisão 0,8 s pode ficar; cura 18 só fica se o autor quiser Espírito curandeiro — decidir (§d.6) |
| `guardiao_pancada_de_galho`, `guardiao_erupcao_de_raizes`, `guardiao_pisada`, `guardiao_investida_de_cipos` | mesmos IDs | manter; preencher telegrafias já existentes (0,8/0,75/0,7/0,6) |

Acrescentar, como `status=pendente` e sem número inventado, os ataques
dos contextos novos do Alaric (pós-dash, pós-esquiva, pulando, caindo)
quando o autor aprovar a matriz — ou deixar fora do CSV até lá e
registrar a decisão. Preencher frame data (janela ativa, knockback,
atordoamento) é trabalho de balanceamento separado; até lá, baixar
`status` de "completo" para "parcial" nas linhas com buraco, para o
status voltar a significar algo.

### c.4 `dados/chefoes.csv` (2 → 16 linhas)

| ID | Fase | Ação |
|---|---|---|
| `guardiao_da_floresta` | 10 | manter 650 HP, 0.65\|0.35, invocação `galho_vivo` ≤2/≤4, janela 1,8 s; **apagar** `fraqueza=fogo`, cena `.tscn` e a nota de divergência resolvida |
| `lucifer` | 151 | manter pendente, limiar 0.5; preencher `estagio=5` |
| novos pendentes | 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150 | `corpo_apodrecido_do_pantano`, `senhor_da_floresta`, `demonio_da_miragem`, `serpente_do_deserto`, `sultao_das_areias`, `gargula_suprema`, `cavaleiro_amaldicoado`, `senhor_do_castelo`, `guardiao_da_lava`, `demonio_do_abismo`, `senhor_do_submundo`, `anjo_caido`, `besta_primordial`, `dracula` — só id/nome/fase/estágio/status; nota com a origem da mecânica (nova/revisar/renomear, §a item 17) |

### c.5 `dados/fases.csv` (10 linhas) e `dados/fase_ondas.csv` (3 linhas)

- `novidade_inimigo_id`: fase 1 `galho_vivo`, 2 `sapo_gigante_venenoso`,
  3 `nevoa_espectral`, 4 `raiz_subterranea`, 5 `inseto_carne`,
  6 `espirito_da_arvore_morta`, 7 `cascudo_apodrecido`, 8–9 nenhum,
  10 `chefao_id=guardiao_da_floresta`.
- Títulos: fase 2 "Asas sobre o Brejo" e fase 3 "O Vulto entre as
  Árvores" e fase 6 "O Druida Corrompido" citam o elenco morto —
  renomear (narrativa propõe, autor aprova). Fase 7 "O Peso da Lama"
  pode ficar (pântano), mas conferir intenção.
- Recompensa em texto livre → criar IDs de item (`pocao_cura_menor`,
  `fragmento_de_aura`, `pocao_purificacao_menor`, `slot_1`…,
  `fragmento_blood_song`) ou declarar que recompensa é texto até o
  sistema de progressão existir (§d.7). **Proposta:** ID desde já, é
  barato e o validador passa a conferir referência.
- Acrescentar `cenario_id` (`floresta_densa` fases 1–9? e `pantano`
  a partir de onde? — o doc 02 diz floresta nas 1–9 avançando ao
  pântano, o doc 03 mistura os dois desde a fase 2; fechar o corte) e
  `variante_trevas`.
- Recalcular totais × trechos e apagar as notas de divergência (§b.3);
  declarar duração normativa.
- `fase_ondas.csv`: migrar `lobo_de_raizes` → `galho_vivo` (3 linhas da
  fase 1, manter `hp_override=24` do tutorial) e **completar as ondas
  das fases 2–10** a partir dos trechos do doc 03 — hoje 9 fases não
  têm onda em dado, só em prosa. Sem isso o prompt 08 não tem o que ler.

### c.6 Ferramentas e prompts (mesma migração)

- `ferramentas/esquemas.py`: `HEROIS_TRAVADOS` com IDs novos,
  `TOTAL_INIMIGOS_COMUNS=45`, `INIMIGOS_POR_ESTAGIO=9`, arquétipos novos
  (§b.4), comentários sem "Lobo/Ogro/Sapo" antigos.
- `ferramentas/validar_pacote.py`: herói da fatia = `alaric`, contagens
  151/16/45/5 no modo completo; modo fatia cobra 10 fases, 7 lacaios
  introduzidos + Guardião (não os 9 — §b.2).
- Regenerar `ferramentas/exemplos/ok`, ajustar `quebrado` para continuar
  quebrando pelos motivos certos, regenerar `exemplos-saida-ok/*.json`.
- Prompts 00-regras, 02, 03, 05, 06, 08, 09, 11: trocar nomes/IDs e
  totais; prompt 03 vira `03-alaric_movimento`. Só então os prompts
  estão enviáveis ao Antigravity.

---

## (d) Lacunas de sistema e propostas

Tudo nesta seção é **proposta** da equipe de design, não decisão do
autor. Nada aqui deve entrar em prompt/CSV como cânone sem aprovação.

### d.1 Customização de slots [PROPOSTA]

Hoje slots 1–3 são fixos por herói. Para "customizável" significar algo:
pool de 2–3 habilidades alternativas por slot desbloqueadas por fragmento
de estágio, troca só na tela de preparação (antes da fase), Ultimate
fixo por herói. Alternativa honesta e mais barata: declarar que na fatia
e no Estágio 1 o kit é fixo e a customização nasce no Marco 3 junto com
o segundo herói. **Recomendação:** declarar fixo na fatia (não prometer
na UI o que o sistema não faz) e desenhar o pool quando os kits dos
heróis 2–5 existirem.

### d.2 Poções / ação `potion` [PROPOSTA]

Fechar: ação semântica `potion` na tabela de entrada (tecla/gamepad/
botão touch), um botão que usa a poção selecionada ou botões separados
cura/purificação; bolsa inicial 2 de cura menor, teto e crescimento por
recompensa; cura maior = +70 HP (2× menor) como ponto de partida;
purificação remove veneno/lentidão sem curar (já é regra); uso 0,7 s
interrompível só por dano pesado (já é regra) — e o que acontece com a
poção se interromper (consome ou não). Origem: recompensa de fase +
checkpoint repõe até o mínimo; sem loja até §d.7 decidir.

### d.3 Dash × esquiva × backdash [PROPOSTA]

Os docs usam os três: esquiva com i-frames (doc 03), backdash com
i-frames (motor/lab), dash que cancela e tem golpe pós-dash (lab).
Proposta: **uma** ação de esquiva/backdash (a do doc 03) e o "dash" do
lab é a investida (frente) e o Slot 2; pós-dash = golpe após investida.
Se o autor quer dash separado (avanço rápido sem ataque), é ação nova
com cooldown próprio e a matriz ganha contexto real. Decidir antes do
prompt 04, porque muda a tabela de entrada e a matriz de 70 golpes.

### d.4 Slow-mo [PROPOSTA]

Gatilho legível e raro: ao atingir marco de combo (50/100) ou ao
esquivar no limite (perfect dodge, que o Combat2D do motor já cita),
tempo a 0,35× por 0,6 s reais, sem custo, com cooldown interno de 5 s
para não virar rotina. Slow-mo como recompensa de variação (ideia do
cálculo de golpes) só depois que decay/anti-spam forem decididos (§b.6).

### d.5 Economia de aura e papel do Ultimate [PROPOSTA]

Declarar: Ultimate é clímax 1×/fase (manter geração atual) **ou**
ferramenta de combo (subir geração: +5 básico/+6 direcional, ou aura
por marco de combo). Recomendação: manter na fatia, medir em playtest
quantas vezes o jogador enche a barra por fase, e só então calibrar —
com o dado da telemetria (`ultimate_used` já está nos eventos).

### d.6 Mecânicas dos lacaios reescritos da fatia [PROPOSTA]

- **Sapo-Gigante Venenoso:** salta entre pontos, cospe projétil de
  veneno telegrafado (dano 7 herdado, velocidade 6 m/s da regra geral);
  ensina investida para fechar distância. Sem voo, sem bicada.
- **Raiz-Subterrânea:** enterrada, marca o solo sob o jogador e surge
  agarrando os pés (prisão curta, ~0,6 s, dano baixo); esmagamento
  (baixo) a expõe/danifica — amarra com o ensino da fase 4. Sem
  explosão nem poça.
- **Inseto-Carne:** enxame de 3–5 insetos fracos (HP baixo por inseto,
  dano de contato pequeno) que cercam; Slot 1 giratório é a resposta —
  amarra com o ensino da fase 5. Conta como 1 vaga de pressão por
  enxame, não por inseto.
- **Espírito da Árvore Morta:** suporte que fortalece aliados (raízes
  que prendem o jogador 0,8 s + buff de dano nos lacaios próximos);
  cura de aliado só se o autor quiser — a ficha diz "alma aprisionada",
  não curandeiro. Alvo prioritário, interrompível — amarra com Slot 2.
- **Musgo-Corpo / Cobra da Floresta** (11–30): variante resistente
  lenta e emboscada baixa, respectivamente, preparando Corpo
  Apodrecido (20) e Senhor da Floresta (30).

### d.7 Progressão/economia [PROPOSTA — decisão do autor]

Três caminhos, do menor ao maior escopo: (1) **sem economia** —
progressão é desbloqueio (heróis, slots, fases) + fragmentos de lore;
layouts de loja/runas são descartados. (2) **Fragmentos como moeda
única** — recompensas já citadas viram gasto em bolsa de poções,
alternativas de slot e runas simples (+% dano/HP/aura). (3) Loja +
runas completas como nos layouts. Recomendação: (1) até a fatia ser
aceita, (2) como desenho do Marco 3; (3) só com decisão explícita,
porque loja/runas são um sistema inteiro (moeda, preços, balanceamento
de 151 fases) que hoje não existe em nenhuma linha de especificação.

### d.8 Escalonamento pós-fatia [PROPOSTA]

Regra para desenhar 11–151 sem inflar HP: cada estágio introduz 9
lacaios em ~1 por 2 fases no primeiro terço, combina nos dois terços
seguintes, chefões em x10/x20/x30; teto de ativos sobe de 4 (fatia)
para 5 (jogo completo) só com peso de pressão somando ≤5; dano dos
lacaios sobe por estágio em degraus pequenos e HP acompanha o dano do
herói esperado (que depende de §d.7). Sem a decisão de progressão,
qualquer número de estágio 2+ é chute — por isso as 36 linhas novas
nascem pendentes (§c.2).

### d.9 Outras lacunas registradas

- Kits completos de Roderick/Morgana/Calenor/Borin (golpes, slots,
  Ultimate, números) e quando cada um entra (§a itens 12–13) — maior
  buraco de design depois das fases 11–151.
- Fichas de 15 chefões, incluindo as duas formas de Drácula/Lúcifer
  além do limiar de 50%.
- Frame data fino de todos os ataques (janela ativa, knockback,
  atordoamento, alcance) e percepção/telegrafia por inimigo.
- Multiplicadores do Pesadelo; o que muda em chefão e em recompensa.
- Recompensa de domínio (combo longo, sem dano, segredo): regra existe
  (`docs/03` §2 item 7), valores não.
- Bestiário/lore como sistema (desbloqueio citado na fase 4, sem tela
  nem dado especificados).

---

## Contagens verificadas (2026-12-24, leitura direta)

| Item | Verificado | Cânone | Falta |
|---|---:|---:|---:|
| Arquivos CSV em `dados/` | 6 | 6 | — |
| Linhas de dados nos CSVs | 54 (heróis 5, inimigos 7, ataques 27, chefões 2, fases 10, ondas 3) | — | — |
| Heróis com números | 1 de 5 (só Alaric, ainda como `libras`) | 5 | 4 kits |
| Lacaios com ficha numérica | 7 de 45 (elenco antigo) | 45 | 38 (2 do E1 + 36 dos E2–E5) |
| Chefões com ficha | 1 de 16 (Guardião) + Lúcifer pendente | 16 | 15 |
| Fases desenhadas | 10 de 151 | 151 | 141 |
| Fases com ondas em CSV | 1 de 10 da fatia | 10 | 9 |
| Ataques em CSV | 27 (10 herói, 13 inimigo, 4 chefão) | 70 só de heróis na matriz do lab | contextos extras + heróis 2–5 |
| Células vazias em `ataques.csv` | 309 de 648 | — | frame data/VFX/SFX |
| Prompts Antigravity | 13 (00–12), nomes antigos | 13 atualizados | migração §c.6 |
| Sistemas inventariados | 30 (9 especificados, 8 parciais, 4 propostas, 9 faltantes) | — | §d |

**Próximo passo de design recomendado:** fechar §b.1/§d.6 (mecânica dos
4 lacaios reescritos) e a decisão de ID de herói (§c.0 item 1), executar
a migração §c com validador verde, e só então liberar os prompts
02/03/06/08/09/11 atualizados para o Antigravity. Customização de
slots, loja/runas e progressão (§d.1, §d.7) são decisões do autor que
não travam a fatia — mas travam qualquer promessa de UI além dela.
