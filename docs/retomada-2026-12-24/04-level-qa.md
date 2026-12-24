# Blood Song — Retomada 04: Level Design, Balanceamento e QA

> Frente: level design / balanceamento / QA (issues **1 — validação da demo**
> e **5 — fatia vertical/playtest**). Data: 2026-12-24.
> Fontes conferidas neste clone (somente leitura; nada foi alterado no clone
> nem no GitHub): `repos/symphony/dados/*.csv`, `docs/03-level-balance-qa.md`,
> `docs/decisoes.md`, `docs/pendencias.md`, `docs/fichas-personagens.md`,
> `docs/entrega-antigravity.md`, `analise/O-QUE-FALTA-PARA-O-ANTIGRAVITY.md`,
> `andamento/ANALISE-ANDAMENTO.md`, `prompts/06/08/09`,
> `agentes/03-level-balance-qa.md` (versão antiga, fora do repo) e
> `fichas-chefoes-100-110-130-140.md` (rascunho).
>
> **Cânone aplicado** (tarefa + `docs/decisoes.md`): 151 fases / 5 estágios;
> fatia vertical fases 1–10 com **Alaric**; 7 dos 9 lacaios do Estágio 1
> estreando um por fase — 1 Galho-Vivo, 2 Sapo-Gigante Venenoso,
> 3 Névoa-Espectral, 4 Raiz-Subterrânea, 5 Inseto-Carne,
> 6 Espírito da Árvore Morta, 7 Cascudo Apodrecido — e Musgo-Corpo e
> Cobra da Floresta só nas fases 11–30; Guardião da Floresta na fase 10
> invocando Galho-Vivo (limiares 65/35%, invocação só na fase B da luta,
> até 2 por vez, 4 no total); janela de combo **1,6 s**; fases comuns de
> **3–5 min**; **portão da fatia vertical** antes de qualquer produção em
> escala. Motor Umbra25D v1.1.0, PC + mobile.

## Resumo executivo

1. **O desenho da fatia vertical está fechado; os dados, não.** `fases.csv`
   cobre só as fases 1–10 (10 de 151) e `fase_ondas.csv` só a fase 1
   (3 linhas). Todos os CSV ainda usam IDs/nomes provisórios supersedidos
   (libras, lobo_de_raizes, corvo_do_pantano…), cenas `.tscn` e fraqueza a
   fogo do Guardião. Se o Antigravity consumir os CSV como estão, a demo
   nasce com o elenco errado.
2. **O remapeamento de nomes em `docs/03` do repo trocou o rótulo, não o
   comportamento** — é a divergência mais grave desta frente: o
   Sapo-Gigante "voa curto" e dá "bicada", a Raiz-Subterrânea "infla,
   pisca e explode" deixando poça venenosa, o Inseto-Carne cria "zona de
   névoa" e o Espírito da Árvore Morta aparece também como
   "Inseto-Carne da Árvore Morta". A seção (b) abaixo entrega o pacote
   1–10 já corrigido semanticamente, preservando ordem de ensino, totais,
   tetos de ativos, checkpoints e recompensas do `03`.
3. **A meta de combos de 200–300 hits é aritmeticamente incompatível com
   os números atuais da fatia** (ver D-09): com dano médio de ~8–12 por
   golpe, 200 hits somam ~1.600–2.400 de dano, mas o Guardião tem 650 HP
   e os lacaios 20–110 HP. Ou a meta vale para alvo de treino/janela
   especial, ou o dano por hit em combo longo precisa de escala própria.
   Isso é decisão de balanceamento a fechar **antes** de validar a demo —
   sem ela, o critério "200+ hits" da issue 1 não é verificável.
4. **Nada aqui autoriza escalar.** Dados das 151 fases e chefões tardios
   podem ser *preparados* (é o que a demo pede), mas produção em escala
   continua atrás do portão: fatia 1–10 jogável + playtest do feel aceito
   (seção c) + validação da demo contra o cânone (seção d).

---

## (a) Estado dos dados de fases e divergências

### A.1 O que existe hoje (contagem verificada no clone)

| Arquivo | Linhas de dados | Cobertura real | Estado |
|---|---:|---|---|
| `dados/fases.csv` | 10 | Fases 1–10 de 151 (6,6%) | `status=completo` nas 10, mas `ondas_status=parcial` em 9 |
| `dados/fase_ondas.csv` | 3 | Só a fase 1 (1+2+3 Galhos) | Fases 2–10 sem nenhuma onda declarada |
| `dados/inimigos.csv` | 7 | 7 de 45 lacaios, IDs antigos | Sem os 9 do Estágio 1 com nomes novos; sem Musgo-Corpo/Cobra |
| `dados/chefoes.csv` | 2 | Guardião (10) e Lúcifer (151) de 16 | Lúcifer quase vazio; faltam 14 chefões, incl. 100/110/130/140 |
| `dados/herois.csv` | 5 | IDs antigos; só "libras" com números | Alaric/Roderick/Calenor/Borin sem ID nem números |
| `dados/ataques.csv` | 27 | 10 do herói + 13 de lacaios + 4 do Guardião | `dono_id=libras`; telegrafia vazia em quase tudo (só Guardião) |

Somando `inimigos_total_esperado` de `fases.csv`: **111 inimigos** nas fases
1–10 (contando o Guardião como 1; os até 4 Galhos invocados são extra).
Durações alvo, tetos de ativos, novidade de golpe/inimigo por fase e
recompensas estão declarados e coerentes com o `03` — essa é a parte boa:
a *estrutura* da fatia está nos dados, falta a *identidade* (IDs novos) e o
*detalhe* (ondas das fases 2–10).

Fora dos CSV: `docs/03` (repo) já está em Umbra25D/Alaric e é a fonte dos
valores canônicos da fatia; `agentes/03` (fora do repo) é a versão antiga
(Godot 4, Libras, 35 inimigos, elenco Lobo/Corvo/Vulto/Ogro/Espírito/
Sapo/Druida) — **não usar como fonte**, só como histórico. Os prompts
06/08/09 ainda falam o elenco antigo inteiro (Lobos, Corvos, Druida,
"Libras") e precisam da mesma migração dos CSV antes de serem executados.
`andamento/` e `analise/` estão coerentes com isto: design ~70%, código do
jogo ~0%, Marco 0 não executado, migração de CSV identificada e não feita.

### A.2 Divergências (ordenadas por gravidade para esta frente)

**D-01 — Remapeamento semântico quebrado em `docs/03` (repo). BLOQUEANTE.**
A troca de elenco foi feita por substituição de nome sobre os arquétipos
antigos, sem reescrever comportamento:

| Fase | Lacaio canônico | Conceito nas fichas do autor | O que o `docs/03` do repo diz hoje |
|---:|---|---|---|
| 1 | Galho-Vivo | Galhos retorcidos, golpes rápidos de ramo | Corpo a corpo, golpe 8 / investida 10 ✔ |
| 2 | Sapo-Gigante Venenoso | **Salta e cospe veneno** | "Voo curto 3,0 m/s", "bicada 6", pousado em galho ✘ (é o Corvo) |
| 3 | Névoa-Espectral | Quase invisível, ataca de surpresa | Rápido, passagem marcada 9, vulnerável 1,2 s ✔ (aceitável) |
| 4 | Raiz-Subterrânea | **Surge do solo, agarra os pés** | "Infla, pisca, explode", poça venenosa 3/s ✘ (é o Sapo antigo) |
| 5 | Inseto-Carne | **Enxame pequeno, ataca em grupo** | "Zona de névoa", lentidão 30%, flutua ✘ (é o Espírito da Névoa) |
| 6 | Espírito da Árvore Morta | Alma aprisionada em árvore retorcida | Suporte com cura/raiz, mas nomeado também "Inseto-Carne da Árvore Morta" ✘ |
| 7 | Cascudo Apodrecido | Casca grossa, golpe de impacto | Tanque 110 HP, pancada 16 ✔ |

Consequência prática: títulos de fase também ficaram órfãos ("Asas sobre o
Brejo" sem ave, "Névoa que Respira" estreando Inseto, "O Druida
Corrompido" sem druida). A correção está na seção (b); o `docs/03` e os
prompts 06/08/09 precisam receber a mesma correção na migração.

**D-02 — CSV com IDs/nomes supersedidos. BLOQUEANTE para consumo.**
`libras/principe/elfa/anao_guerreiro`, os 7 lacaios antigos, `cena`
apontando para `.tscn` (Godot) e `fraqueza=fogo` no Guardião (removida na
reconciliação). O próprio `dados/README.md` avisa. Migração de IDs +
fusão dos dois dialetos de CSV já está registrada em `docs/pendencias.md`;
esta frente só reforça: **nenhum número deve ser consumido pelo
Antigravity antes da migração conferida** (checklist em d.2).

**D-03 — Ondas só da fase 1.** `fase_ondas.csv` tem 3 linhas; as fases
2–10 não têm encontro declarado em dado, só em prosa no `03`. Sem onda em
dado, não há como o validador conferir total/teto de ativos — e foi assim
que as somas erradas de D-04 passaram. A seção (b.3) entrega as ondas
2–10 prontas para virar CSV.

**D-04 — Totais de fase × soma dos trechos não fecham (4 casos).**
Registrados nas notas do próprio `fases.csv` e um não registrado:
fase 5 (trechos somam 5 do lacaio de estreia, total diz 4), fase 6
(4 × 3), fase 8 (9 Galhos com tutorial × 7) e fase 2 (trechos somam
5 do lacaio ranged, total diz 4 — conferido nesta análise). Resolução
adotada em (b): **o total da tabela é o cânone**; os trechos foram
reajustados e tutoriais controlados usam bonecos de treino que não contam
no total de combate (regra de contagem explícita em b.1).

**D-05 — Cobertura de campanha: 10/151 fases, 2/16 chefões, 7/45 lacaios.**
Esperado nesta etapa (fatia vertical primeiro), mas a demo em andamento
pede "dados da campanha de 151 fases" — gerar as 141 linhas restantes é
trabalho de *dado* (estrutura, estágio, chefão, cenário), não de level
design fino; o desenho fase a fase dos estágios 2–5 continua atrás do
portão. Risco a vigiar na validação: a demo apresentar 151 fases
"prontas" quando só a estrutura existe (ver d.3, item C-02).

**D-06 — Chefões 100/110/130/140: ficha existe como rascunho, dado não.**
`fichas-chefoes-100-110-130-140.md` traz mecânicas novas coerentes com o
cânone (limiares 65/35%, invocação ≤2/≤4 só na fase B, telegrafias,
janelas), mas HP absoluto **PENDENTE** (sem progressão do herói nos
estágios 4–5), slow-mo sem duração/fator, aparelho mobile de referência
indefinido e conferência contra as issues em aberto. Nada disso entra em
`chefoes.csv` ainda — correto para o portão, mas a demo não pode
"implementar chefões" além do Guardião sem fechar esses pendentes ou
declarar placeholder.

**D-07 — Telegrafia e campos de combate vazios nos CSV.** Em
`ataques.csv`, `telegrafia_s` só está preenchida nos 4 ataques do
Guardião; `inicio/duracao_janela_ativa`, knockback e atordoamento estão
vazios em tudo. A regra canônica (telegrafia ≥0,45 s; pesados ≥0,75 s)
não é verificável por dado hoje. Idem `alcance_percepcao_m` vazio em
`inimigos.csv` e velocidade do lacaio explosivo antigo "a definir".

**D-08 — Divergências já reconciliadas que ainda vivem nos dados.**
Combo 1,6 s (canônico) × sugestão 1,2 s citada na nota de `herois.csv`;
Guardião 65/35% + Galho-Vivo (canônico) × 67/33% + Vultos citados na nota
de `chefoes.csv`. As notas registram a divergência, o que é bom, mas nota
não é dado: na migração, essas notas devem sair para não serem lidas como
alternativa válida por quem consome.

**D-09 — Meta de 200–300 hits × HP/dano atuais. DECISÃO PENDENTE.**
Aritmética com os números do `03` §5: neutro 8/8/12, direcionais 10–18,
Slots 16–22, Ultimate 60. Um combo de 200 hits a ~8 de dano médio =
~1.600 de dano — 2,5× o HP inteiro do Guardião (650) e ~15–80× o HP de
um lacaio. Na fatia vertical como balanceada, **não existe alvo que
sobreviva a 200 hits**, logo a meta não pode ser critério de aceite da
demo sem uma destas definições (escolher uma, registrar em `decisoes.md`):
(i) meta vale em alvo de treino/boneco ou janela especial de chefão
tardio com HP próprio; (ii) dano por hit decai em combo longo (escala de
combo), permitindo 200 hits dentro de 650 HP; (iii) meta é do jogo
completo com progressão (herói/equipamento dos estágios 4–5), e na fatia
o critério é outro (ex.: sustentar 50+ hits sem repetir golpe, marcos
10/25/50 do `03`). Recomendação desta frente: **(iii) para a fatia +
(i) como prova técnica no lab**, sem inflar HP de lacaio para caber combo.

**D-10 — Slow-mo sem números.** Presente no pedido da demo e nas fichas
de chefões (esquiva perfeita, quebra de postura/placa), mas duração,
fator de tempo e gatilhos exatos não estão fechados em nenhum dado.
Para QA, slow-mo sem número é não-verificável: fechar valores iniciais
(proposta em c.4) e tratá-los como calibragem de playtest, não cânone.

**D-11 — Duração somada dos trechos × alvo.** Somando os tempos de trecho
do `03`, várias fases encostam ou passam do teto (ex.: fase 9 soma
~330 s de trechos para alvo de 300 s; fase 7 ~310 s para 240–300 s).
Não é erro fatal — trecho é estimativa de primeira viagem — mas o
playtest (c) deve medir tempo real por fase e o dado `duracao_alvo_*`
deve ser revisto com a medição, não o contrário.

**D-12 — Mobile sem aparelho de referência.** Meta de 60 fps e leitura de
telegrafia no mobile aparecem em todo o pacote, mas o aparelho de teste
segue PENDENTE (fichas de chefões, pendências item 8) e o motor v1.1.0 é
Linux/Windows (spike Android no Marco 0). Playtest mobile (c) fica
condicionado a essa definição; até lá, validar layout de toque em
emulador/resolução apenas como leitura, não como desempenho.


---

## (b) Pacote da fatia vertical pronto — fases 1–10

Este pacote **corrige a semântica** (D-01) e **fecha as ondas** (D-03/D-04)
preservando do `03`: ordem de ensino, totais por fase, tetos de ativos,
checkpoints, recompensas, durações alvo e números-base. O que é proposta
nova desta frente está marcado **[proposta]**; o resto é cânone ou número
herdado do `03` §5 (ponto de partida de playtest, não cânone de balanceamento).

### b.1 Regras do pacote

- **Um conceito novo por vez:** fases 1–8 estreiam no máximo um golpe e um
  lacaio; fase 9 combina; fase 10 examina (chefão). Nenhum lacaio aparece
  antes da sua fase de estreia; Musgo-Corpo e Cobra da Floresta **não**
  aparecem na fatia (estreia nas 11–30).
- **Regra de contagem:** o total da fase conta inimigos de combate.
  Bonecos de treino de tutorial (fases 3, 5, 8) não contam, não dão aura
  e não podem matar o jogador.
- **Pressão simultânea:** máx. ativos por fase conforme tabela; no máx. 2
  corpo a corpo atacando ao mesmo tempo nas fases 1–6, 3 nas 7–9; no máx.
  1 lacaio de controle/suporte por vez na fatia (Inseto-Carne ou Espírito);
  Cascudo conta como 2 vagas de pressão. Inimigo não ataca fora de tela.
- **Leitura:** telegrafia visual + sonora ≥0,45 s (pesados ≥0,75 s);
  plataformas críticas ≥2,2 m de largura; checkpoint nunca obriga repetir
  >90 s de conteúdo dominado; nenhuma fase comum exige Ultimate, farm ou
  conhecimento externo.
- **IDs propostos** para a migração de CSV (padrão sem acento já usado no
  repo): `alaric`, `galho_vivo`, `sapo_gigante_venenoso`,
  `nevoa_espectral`, `raiz_subterranea`, `inseto_carne`,
  `espirito_arvore_morta`, `cascudo_apodrecido`, `guardiao_da_floresta`
  (este já existe). **[proposta de nomenclatura, confirmar na migração]**

### b.2 Os 7 lacaios corrigidos (conceito do autor × comportamento jogável)

Números herdados do arquétipo correspondente no `03` §5.2, com o
comportamento reescrito para o conceito da ficha. HP/dano/cooldown/aura
são os mesmos de partida; o que muda é **o que o inimigo faz**.

| Fase | Lacaio | Papel | HP | Ataques (dano) | Cooldown | Aura | Comportamento corrigido |
|---:|---|---|---:|---|---:|---:|---|
| 1 | Galho-Vivo | Corpo a corpo | 32 (24 no tutorial) | Golpe de ramo 8; investida 10 | 1,4 s | +4 | Avança em linha, estala os galhos antes de investir. Sem mudança. |
| 2 | Sapo-Gigante Venenoso | À distância | 24 | Cuspe venenoso 7 (projétil 6 m/s); salto de reposição 6 **[proposta: substitui "bicada"]** | 2,2 s | +4 | **Não voa.** Fica em margem/plataforma, infla a garganta (telegrafia) e cospe; se o jogador fecha distância, salta para longe. Poça venenosa pequena onde o cuspe acerta o chão: 3/s por 4 s, borda clara **[proposta: herda a poça do arquétipo explosivo antigo, que pertencia ao sapo]** |
| 3 | Névoa-Espectral | Rápido | 28 | Passagem 9 | 2,6 s | +5 | Quase invisível parado; **materializa e marca a linha** antes de atravessar; vulnerável 1,2 s após a passagem. A marca é o que torna o "ataque de surpresa" justo. |
| 4 | Raiz-Subterrânea | Agarrador de área | 20 **[proposta: HP do arquétipo antigo; validar]** | Agarre de pés 6 + prisão 0,8 s; chicote de raiz 8 **[proposta]** | 2,0 s | +4 | **Não explode.** Enterrada, só aparece o montículo/raiz fina e um tremor de telegrafia sob o jogador; surge e agarra. **Esmagamento (baixo) sobre o montículo a expõe** atordoada — é a lição da fase 4. Sem poça. |
| 5 | Inseto-Carne | Enxame/controle | 40 (pool do enxame) | Mordidas do enxame 5; grude que reduz velocidade em até 30% (piso de 65%) **[proposta: herda os números do controlador antigo]** | 3,5 s | +6 | **Não é névoa.** Nuvem de insetos que persegue devagar; se encosta, gruda e lentifica até ser dispersada. **Slot 1 (giro) dispersa o enxame** — é a lição da fase 5. Borda do enxame sempre visível; nunca cobre a tela no mobile. |
| 6 | Espírito da Árvore Morta | Suporte | 56 | Raiz de prisão 6 + 0,8 s; canal de seiva espectral cura aliado 18 | Raiz 4 s; cura 6 s | +8 | Alma presa na árvore retorcida: fica atrás dos aliados, feixe de seiva bem visível, cura interrompível por dano pesado/lançador/esmagamento, com alcance e linha de visão. Nome único: **não** "Inseto-Carne da Árvore Morta". |
| 7 | Cascudo Apodrecido | Tanque | 110 | Pancada de casca 16; onda de impacto no chão 12 | 2,8 s | +8 | Casca grossa, golpes lentos; guarda aberta 1,5 s após a pancada; não é lançado; conta 2 vagas de pressão. Sem mudança de conceito. |

Interações de ensino embutidas: investida fecha distância do Sapo (2);
lançador pega a Névoa na janela pós-passagem (3); esmagamento expõe a
Raiz e quebra piso (4); Slot 1 dispersa enxame (5); Slot 2 alcança o
Espírito atrás da linha (6); Slot 3 pressiona o Cascudo à distância (7);
Ultimate é escolha, nunca obrigação (8).

### b.3 Fases 1–10: encontros, checkpoints, recompensas

Ondas fechadas contra os totais de `fases.csv` (111 no total). "Ativos"
é o teto simultâneo; ondas com soma maior que o teto entram em sequência
curta dentro da arena. Títulos marcados **[renomear]** são os órfãos de
D-01 — proposta de título novo ao lado.

**Fase 1 — "O Primeiro Corte"** · 3 min · máx. 3 ativos · estreia: neutro
N-N-N + Galho-Vivo · checkpoints: início, antes da arena final ·
recompensa: poção de cura menor + lore "A Floresta que Escuta".
Ondas: tutorial de movimento (sem inimigo) → 1 Galho (HP 24) → plataformas
→ arena: 2 Galhos, depois 3 Galhos. **Total 6 Galhos.** ✔ (já é o que
`fase_ondas.csv` declara, trocando o ID)

**Fase 2 — "Asas sobre o Brejo" [renomear: "Veneno sobre o Brejo"]** ·
3–4 min · máx. 4 · estreia: frente (investida) + Sapo-Gigante Venenoso ·
checkpoints: início, após a primeira passarela · recompensa: fragmento
de aura. Ondas: vão de investida (sem inimigo; cair = voltar à margem,
sem dano) → 1 Sapo em margem oposta cuspindo → passarelas com 2 Sapos em
alturas diferentes (só um cospe por vez nos primeiros 20 s) → arena da
margem: 2 Galhos + 1 Sapo, depois 3 Galhos. **Total 5 Galhos + 4 Sapos
= 9.** (Fecha D-04 da fase 2: a segunda onda da arena não traz Sapo novo.)
Segredo: plataforma alta atrás da cachoeira de lama, lore + aura.

**Fase 3 — "O Vulto entre as Árvores" [renomear: "A Névoa entre as
Árvores"]** · 3–4 min · máx. 4 · estreia: cima (lançador) +
Névoa-Espectral · checkpoints: base da árvore, plataforma intermediária ·
recompensa: poção de purificação menor. Ondas: tutorial do lançador em
boneco de raízes + 1 Galho lançável → subida (1 Sapo em plataforma fixa
no topo) → 1 Névoa isolada em galho largo → copa: 2 Névoas alternando
(nunca atacam juntas), depois 2 Galhos + 1 Névoa + 1 Sapo.
**Total 3 Galhos + 2 Sapos + 3 Névoas = 8.**

**Fase 4 — "Lama e Veneno"** · 4 min · máx. 4 · estreia: baixo
(esmagamento) + Raiz-Subterrânea · checkpoints: entrada do pântano, antes
da arena de fechamento · recompensa: poção de purificação + bestiário da
Raiz. Ondas: piso de raízes quebrável com esmagamento (sem inimigo) →
1 Raiz isolada (montículo telegrafado; tutorial de expor com esmagamento)
→ ilhas do pântano: 2 Raízes em ilhas separadas + 1 Sapo ao fundo →
arena da lama: 3 Galhos + 1 Raiz, depois 2 Névoas + 1 Raiz.
**Total 3 Galhos + 1 Sapo + 2 Névoas + 5 Raízes = 11.** Regra de cena:
montículo nunca sob checkpoint nem em plataforma obrigatória sem rota
alternativa; no máx. 2 prisões de raiz ativas ao mesmo tempo **[proposta,
substitui a antiga regra das 2 poças]**.

**Fase 5 — "Névoa que Respira" [renomear: "O Enxame que Respira"]** ·
4 min · máx. 4 · estreia: Slot 1 (Corte Giratório) + Inseto-Carne ·
checkpoints: antes da área do enxame, centro da fase · recompensa:
**Slot 1 desbloqueado**. Ondas: pedra de aura + tutorial do Slot 1 em
bonecos agrupados → 1 enxame isolado (ensina grude/lentidão e dispersão
com giro) → caminho de lanternas: 1 enxame + 3 Galhos, depois 1 enxame +
1 Sapo → arena: 1 enxame + 3 Galhos, depois 2 Névoas + 1 Raiz.
**Total 6 Galhos + 1 Sapo + 2 Névoas + 1 Raiz + 4 enxames = 14.**
(Fecha D-04: 4 enxames, não 5; última onda sem enxame novo.) No máx. 1
enxame ativo por vez.

**Fase 6 — "O Druida Corrompido" [renomear: "A Árvore Morta"]** · 4 min ·
máx. 4 · estreia: Slot 2 (Investida Aprimorada) + Espírito da Árvore
Morta · checkpoints: entrada do círculo, após a primeira arena ·
recompensa: **Slot 2 desbloqueado** + lore da corrupção. Ondas: corredor
de espinhos (tutorial do Slot 2, sem inimigo) → 1 Espírito atrás de
2 Galhos (feixe de cura ensina prioridade) → círculo externo: 1 Espírito
+ 2 Sapos em posições opostas → arena ritual: 1 Espírito + 3 Galhos,
depois 2 Névoas + 1 enxame. **Total 5 Galhos + 2 Sapos + 2 Névoas +
1 enxame + 3 Espíritos = 13.** (Fecha D-04: 3 Espíritos, não 4.) Cura de
18/6 s não pode superar o dano médio do combo básico — se superar no
playtest, o ajuste é na cura, não no HP dos aliados.

**Fase 7 — "O Peso da Lama"** · 4–5 min · máx. 4 (Cascudo = 2 vagas) ·
estreia: Slot 3 (Projétil Vermelho, 10 s + 15 de aura) + Cascudo
Apodrecido · checkpoints: antes da ponte, antes da arena do Cascudo ·
recompensa: **Slot 3 desbloqueado** + poção de cura maior. Ondas: alvos
de pedra (tutorial do Slot 3) → ponte de troncos: 2 Sapos + 2 Névoas em
sequência (trechos seguros marcados) → primeiro Cascudo sozinho por 45 s,
depois +2 Galhos um de cada vez → pântano profundo: 1 Cascudo + 1 Espírito
(sem cura infinita), depois 2 Raízes + 1 Névoa + 1 enxame.
**Total 2 Galhos + 2 Sapos + 3 Névoas + 2 Raízes + 1 enxame + 1 Espírito
+ 2 Cascudos = 13.**

**Fase 8 — "A Canção Vermelha"** · 4–5 min · máx. 4 · estreia: Slot 4
Ultimate (barra cheia, 100) · nenhum lacaio novo · checkpoints: início,
meio, antes da arena final · recompensa: **Ultimate desbloqueado** + lore
das cinco Auras. Ondas: santuário da aura (tutorial do Ultimate em
bonecos agrupados, barra cheia só aqui — bonecos não contam) → floresta:
2 Névoas, 2 Sapos e 1 enxame em encontros separados → arena da canção:
1 Cascudo + 2 Galhos; 1 Espírito + 2 Raízes + 1 Névoa; 1 enxame +
3 Galhos → rota de domínio opcional: 2 Galhos + aura cheia/poção.
**Total 7 Galhos + 2 Sapos + 3 Névoas + 2 Raízes + 2 enxames + 1 Espírito
+ 1 Cascudo = 18.** (Fecha D-04: 7 Galhos de combate; os 4 do tutorial
viraram bonecos.) Ultimate deve ser opção forte, nunca obrigação.

**Fase 9 — "A Prova das Raízes"** · 5 min · máx. 4 · nenhuma regra nova ·
checkpoints: início, após a segunda arena, antecâmara · recompensa:
poção maior + acesso à arena do Guardião (segredo: aura cheia). Ondas:
subida das raízes: 2 Sapos + 1 Névoa → arena da matilha: 3 Galhos +
1 Raiz, depois 2 Névoas + 1 enxame → arena do ritual: 1 Espírito +
2 Galhos + 1 Sapo, depois 1 Espírito + 1 Cascudo → travessia final
(vãos, piso quebrável, 2 Raízes em ilhas) → antecâmara: checkpoint, cura,
preparação de slots. **Total 5 Galhos + 3 Sapos + 3 Névoas + 3 Raízes +
1 enxame + 2 Espíritos + 1 Cascudo = 18.**

**Fase 10 — "Guardião da Floresta"** · 3–5 min (luta 2–3,5 min) · máx. 3
ativos contando o chefão · checkpoints: imediatamente antes da arena
(cura, poções repostas até o mínimo de 2, preparação de slots) ·
recompensa: fragmento da Blood Song do Estágio 1 + tela de resultados.
Guardião HP 650, sem fraqueza elemental, não é lançado, sem dano de
contato passivo alto. Fase A (100–65%): pancada de galho 16 (telegrafia
0,80 s, janela 1,4 s), erupção de raízes 12 + prisão 0,7 s (zonas
marcadas 0,75 s), pisada com onda 14 (0,70 s). Fase B (65–35%): soma
investida de cipós 12/cipó (0,60 s) e **invoca Galho-Vivo: até 2 por vez,
4 no total, só nesta fase**, com pausa/janela de 1,8 s após invocar.
Fase C (<35%): sequências mais rápidas, raízes em padrão duplo, pisada +
cipós, **sem invocações novas**. **Total: Guardião + até 4 Galhos.**

### b.4 Curva e números-base (herdados do `03`, para playtest)

Mortes aceitáveis em primeira passagem (referência de detecção de pico,
não meta de punição): fases 1–2: 0–1; 3–4: 0–2; 5–6: 1–2; 7–9: 1–3;
10: 1–4. Dificuldade sobe por combinação/terreno, não por inflação de HP.
Alaric: HP 100, corrida 5,2 m/s, pulo 2,4 m (ápice 0,38 s), esquiva
3,2 m/0,28 s com 0,22 s de invulnerabilidade e cooldown 0,65 s, poção
menor +35 HP em 0,7 s, aura 0–100 (+3 golpe básico, +4 direcional, +4 ao
derrotar lacaio comum, +8 Cascudo/Espírito, +2 ao receber dano, volta a
50 ao morrer), **janela de combo 1,6 s** (dano recebido reduz a janela
restante pela metade, não zera). Golpes: neutro 8/8/12; cima 10; frente
12; baixo 18; Slot 1: 16, cd 6 s; Slot 2: 20, cd 8 s; Slot 3: 22, cd 10 s
+ 15 de aura; Ultimate: 60, barra cheia. Todos os números em dado
editável (CSV→JSON), nenhum hardcoded.

### b.5 O que ainda falta para o pacote ser executável (não inventar)

1. **Migração dos CSV** para os IDs novos + ondas das fases 2–10 a partir
   de b.3 + telegrafias preenchidas (D-02/D-03/D-07) — frente de dados,
   com validador verde.
2. **Correção do `docs/03` e dos prompts 06/08/09** com a semântica de
   b.2 e os títulos novos (D-01) — sem isso, o Antigravity recebe duas
   ordens contraditórias.
3. **Decisão D-09** (o que "200–300 hits" significa na fatia) e **números
   iniciais de slow-mo** (D-10).
4. **Marco 0 / prompt 00** (inventário real do Umbra25D: flipbook, texto,
   chefão em 3 fases + invocação, spike Android) — sem ele, não se sabe
   se a fatia cabe no motor como desenhada.
5. Diálogos das fases 1–10 fechados (narrativa) e ficha técnica estética
   (arte) — não travam o protótipo de combate com placeholder, travam a
   fatia "apresentável".
6. Aparelho mobile de referência (D-12) para o critério de 60 fps.


---

## (c) Roteiro de playtest do feel (issue 5)

Objetivo: responder com evidência, não impressão — (1) o combate do
Alaric é divertido, responsivo e legível? (2) o jogador aprende golpes e
lacaios sem texto longo? (3) ritmo/dificuldade da fatia servem de base
para as 151 fases? O playtest é o **portão**: sem aceite aqui, não há
produção em escala, por mais pronta que a demo pareça.

### c.1 Formato

- **Rodada 1 (feel, antes das 10 fases):** arena controlada de combate
  (1 Galho, depois 3 Galhos, depois 1 Cascudo) + fase 1. Serve para
  fechar responsividade, hitstop, janela de combo e slow-mo sem esperar
  a fatia inteira. Participantes: o autor + 3–5 jogadores de ação 2D.
- **Rodada 2 (fatia completa):** 5–8 jogadores por plataforma, perfil
  misto (ação 2D, casual mobile, ≥2 sem familiaridade com hack and
  slash). Sessão de 35–50 min, fases 1–10, pausa só entre fases. PC com
  teclado e gamepad; mobile em aparelho real (condicionado a D-12).
- **Regras de observação:** não explicar golpe antes da fase que o
  ensina; não ajudar em morte repetida antes de registrar 3 tentativas;
  anotar sem interromper; pergunta só nos blocos (c.3). Build com
  telemetria local ligada (c.5) e versão/commit registrados na ficha.

### c.2 Tarefas e registro por fase

Registrar por jogador × fase: tempo, mortes (e causa), dano recebido por
fonte, poções usadas, uso de cada golpe (N-N-N, cima, frente, baixo,
Slots 1–4, esquiva) com acerto/erro, maior combo e motivo da quebra,
quedas de plataforma, pontos de confusão de rota. No mobile: toques
errados, botão acionado sem intenção, dedo cobrindo telegrafia. No
Guardião: mortes por ataque, tempo de luta, invocações enfrentadas, se
percebeu as janelas (pós-pancada 1,4 s, pós-invocação 1,8 s).

Critérios de aprendizagem observáveis (um por fase, do pacote b.3):
1) N-N-N completo sem instrução na arena final; 2) investida para fechar
distância do Sapo ou atravessar o vão (≤2 quedas); 3) lançar e acertar no
ar; 4) expor a Raiz com esmagamento e quebrar o piso; 5) dispersar o
enxame com Slot 1; 6) priorizar o Espírito antes da segunda cura;
7) punir a janela do Cascudo e não torrar a aura antes da arena final;
8) decidir guardar/gastar o Ultimate; 9) concluir sem depender de
Ultimate em toda arena; 10) ler zonas de raiz e onda da pisada.

### c.3 Perguntas (blocos curtos, escala quando indicado)

Após a fase 3: golpe mais rápido/lento de entender; lançador útil ou só
bonito; algum lacaio injusto, por quê. Após a fase 6: percebeu a
prioridade do Espírito; enxame criou tensão ou só irritou; Slots 1–2
diferentes o bastante do básico. Após a fase 10 (escala 1–5): sensação de
acertar; velocidade do Alaric; peso dos golpes; Guardião difícil/justo/
confuso; fase que rejogaria e fase que pularia; no mobile, botão fora do
lugar/pequeno; entendeu a barra de aura sem explicação. E a pergunta do
feel que importa para o autor: **o combate lembra a referência que ele
pediu (superar o feel do gênero, gravidade Castlevania, dano localizado
legível) ou ainda parece placeholder?** — resposta registrada literal.

### c.4 Métricas, limiares e ajuste de feel

| Métrica | Saudável (passa) | Alerta (ajustar e retestar) |
|---|---|---|
| Tempo por fase comum | 3–5 min (mediana) | >6 min por confusão ou HP excessivo |
| Mortes até a fase 5 | 0–3 no total (perfil médio) | Morte repetida no mesmo encontro (≥3 no mesmo ponto) |
| Aprendizagem | Critério da fase cumprido sem ajuda pela maioria | Jogador não descobre o golpe direcional da fase |
| Uso de golpes | Todos os direcionais aparecem naturalmente | Só N-N-N (o resto não compensa) ou só Slot |
| Combo | Marcos 10/25 atingidos na fatia; quebra por decisão/erro legível | Contador quebra "sozinho" (janela 1,6 s curta na prática) |
| Ultimate | Usado por escolha sob pressão | Guardado para sempre ou gasto sem entender |
| Dano por lacaio | Distribuído entre tipos | Um tipo responde por dano desproporcional |
| Guardião | Mortes caem após aprender padrões; luta 2–3,5 min | Morte sem saber o que atingiu; luta >5 min (esponja) |
| Mobile | Erros de toque raros e recuperáveis | Esquiva/ataque trocados com frequência |
| Desempenho | 60 fps nas cenas da fatia (aparelho de referência) | Queda de fps em enxame/invocação/partícula |

**Feel — parâmetros a calibrar um por vez** (nunca HP + dano +
simultaneidade juntos; registrar valor, motivo e resultado): janela de
combo 1,6 s (canônica — só muda com ordem do autor; o que se calibra é o
que a alimenta: tempo de golpe, hitstop, decay/anti-spam se adotados);
hitstop (referência do lab: ~100 ms); gravidade assimétrica Castlevania
(subida −36, descida −52 m/s², jump cut 0,45, apex hang 0,75, coyote
83 ms, buffer 100 ms — confirmar no motor, prompt 00); esquiva
(0,22 s de invulnerabilidade); **slow-mo [proposta inicial]**: gatilho =
esquiva perfeita em ataque telegrafado e quebra de postura/placa;
duração 0,35 s a 25% da velocidade, sem pausar a janela de combo —
calibrar na rodada 1 e registrar como proposta aceita ou corrigida.
Dano localizado: legível no ponto do golpe sem virar ruído (nível de
ferida/sangue é decisão do autor, ainda aberta).

### c.5 Telemetria mínima (local, sem dado pessoal, sem conta)

`level_started/completed`, `player_died` (causa), `checkpoint_reached`,
`attack_used` (tipo, acerto/erro), `combo_ended` (maior combo, motivo),
`damage_taken` (fonte), `enemy_defeated` (tipo), `slot_used`,
`ultimate_used`, `potion_used`, `boss_phase_changed`, `boss_defeated`,
mais fps médio/mínimo por cena. Saída: arquivo local ou painel de debug
da build de teste; a ficha do playtest referencia build/commit e o
arquivo de telemetria de cada sessão.

### c.6 Critério de aceite do portão (issue 5)

A fatia passa no portão quando, numa rodada 2 completa: maioria conclui
1–10 sem ajuda externa; medianas de tempo dentro de 3–5 min/fase comum;
nenhum encontro concentra mortes repetidas sem leitura; todos os golpes
são usados naturalmente; Guardião vencível sem Ultimate e sem farm;
60 fps no aparelho de referência; zero bug de bloqueio de progresso,
queda infinita ou checkpoint inválido. Falhou em qualquer item =
ajuste + reteste do trecho afetado, **não** avanço para estágios 2–5.

---

## (d) Roteiro de validação da demo do Antigravity (issue 1)

A demo em andamento (GDD → dados das 151 fases → chefões → combate
200+ hits/slow-mo → visual → demo jogável) é validada **contra o cânone**,
nunca o contrário: divergência volta para correção, não vira cânone.
Menções no ditado a "oito chefes"/"sete itens" não alteram os 16 chefões
travados.

### d.1 Entrada exigida (sem isto, não validar)

Build executável identificada (versão/commit), GDD entregue, dados
gerados a partir dos CSV migrados (não números só em prompt/código),
relatório do Antigravity por item (o que fez, comandos, checks), e
declaração explícita do que é placeholder. Demo sem build ou só com
vídeo/print é **não validável** — registrar e devolver.

### d.2 Checklist objetivo (passa / falha / não se aplica, com evidência)

**Cânone e estrutura**
- [ ] C-01 151 fases / 5 estágios / 16 chefões / 45 lacaios (9 por
  estágio) / 10 cenários / 5 heróis sem Seraphina; comandantes humanos
  em 30/60/90/120; Anjo Caído 130, Besta Primordial 140, Drácula 150
  (duas formas), Lúcifer 151 (humana → demônio, último).
- [ ] C-02 Escopo honesto: o que a demo mostra como jogável é só o que
  está jogável; dado estrutural das 151 fases não é apresentado como
  151 fases desenhadas (D-05). Produção em escala não começou antes do
  portão (c.6).
- [ ] C-03 Fatia 1–10 com Alaric; estreia um lacaio por fase na ordem
  canônica; Musgo-Corpo/Cobra ausentes da fatia; nenhum lacaio antes da
  sua fase; comportamento conforme b.2 (Sapo não voa, Raiz não explode,
  Inseto é enxame, Espírito é suporte de nome único).
- [ ] C-04 Guardião: 65/35%, invocação de Galho-Vivo só na fase B,
  ≤2 ativos, ≤4 no total, janela pós-invocação 1,8 s, sem fraqueza a
  fogo, sem dano de contato passivo alto.
- [ ] C-05 Nomes/IDs novos em tudo que o jogador vê e nos dados (zero
  Libras/Lobo/Corvo/Druida/Ogro/Vulto/Espírito da Névoa/Sapo Venenoso
  antigo); zero resíduo Godot (`.tscn`, GDScript) — motor Umbra25D.

**Combate e números**
- [ ] C-06 Direcionais N-N-N/cima/frente/baixo + Slots 1–4; custos
  6 s/0, 8 s/0, 10 s/15 de aura, Ultimate = barra cheia (100); ordem de
  desbloqueio 2/3/4/5/6/7/8 conforme b.3; slot bloqueado não dispara.
- [ ] C-07 **Janela de combo 1,6 s** medida em jogo (não só declarada);
  marcos e quebra conforme b.4.
- [ ] C-08 Combo longo conforme a decisão D-09 registrada (sem decisão,
  este item é **falha por indefinição**, não passa por omissão); variar
  golpes sustenta, repetir o mesmo não é a estratégia ótima.
- [ ] C-09 Slow-mo presente nos gatilhos combinados, com duração/fator
  declarados em dado e sem quebrar a janela de combo (D-10).
- [ ] C-10 Dano localizado visível no ponto do golpe; gravidade
  Castlevania e movimentação (pulo duplo, coyote, buffer) conforme
  parâmetros registrados; telegrafias ≥0,45 s / pesados ≥0,75 s.
- [ ] C-11 Números vindos dos CSV migrados via conversor, validador do
  pacote limpo; nenhum número de balanceamento só em prompt/código;
  totais/tetos de ativos por fase conferem com b.3 (tabela de
  conferência no relatório).

**Fases, ritmo e QA**
- [ ] C-12 Fases 1–9 jogáveis de ponta a ponta, checkpoints e
  recompensas de b.3, sem bloqueio/queda infinita/checkpoint inválido;
  percurso evidenciado (headless/debug ou gravação).
- [ ] C-13 Duração medida por fase (não declarada): mediana 3–5 min nas
  comuns; luta do Guardião 2–3,5 min para quem aprendeu.
- [ ] C-14 Build limpa, `ctest` do motor ≥7.625 checks e 0 falhas (sem
  regressão no Umbra25D), checks novos nomeados para o que é regra.
- [ ] C-15 60 fps nas cenas da fatia no aparelho de referência (ou
  declaração de que mobile ainda é spike — nesse caso, item fica
  "não se aplica" registrado, não "passa").
- [ ] C-16 Arte no traço aprovado (desenho gótico à mão / Demon Slayer,
  fidelidade à imagem aprovada); nada dos sprites procedurais rejeitados;
  silhuetas dos 7 lacaios distinguíveis em tamanho de gameplay.

### d.3 Registro de divergências e veredito

Cada falha vira uma linha no registro (arquivo da rodada de validação,
referenciando build/commit):

| # | Item (C-xx) | Esperado (cânone/fonte) | Encontrado (evidência) | Gravidade | Correção pedida | Estado |
|---|---|---|---|---|---|---|
| V-01 | ex. C-03 | Sapo cospe veneno, não voa (b.2) | Sapo voa e bica (vídeo 0:42) | Bloqueante | Reescrever comportamento | Aberta |

Gravidades: **bloqueante** (cânone, progresso, crash, número errado em
dado), **maior** (feel/leitura/ritmo fora do limiar de c.4), **menor**
(polimento). Veredito da rodada, um de três, sempre por escrito:
**aceita** (zero bloqueante/maior aberta), **aceita com correções**
(só menores, com prazo e reteste), **devolvida** (qualquer bloqueante ou
maior — volta ao Antigravity com o registro; a correção é revalidada nos
itens afetados + regressão C-14). Nenhum item "passa" por declaração do
construtor: passa por evidência (build jogada, dado conferido, check
verde, medição registrada).

### d.4 Ordem de validação recomendada

1. GDD contra C-01/C-02 (papel, rápido — pega desvio de escopo cedo).
2. Dados das 151 fases contra C-01/C-05/C-11 (estrutura e IDs; level
   design fino só 1–10).
3. Combate em arena controlada contra C-06–C-10 (é a rodada 1 de c.1).
4. Fatia 1–10 completa contra C-03/C-04/C-12/C-13 + playtest (c).
5. Só então chefões tardios e conteúdo em escala — atrás do portão.

---

## Pendências que esta frente devolve (decisão de quem)

1. **Autor:** D-09 (significado de 200–300 hits na fatia), nível de
   dano localizado/sangue em tela, aparelho mobile de referência,
   títulos renomeados de b.3 (aprovar ou trocar).
2. **Dados/migração:** CSV para IDs novos + ondas 2–10 de b.3 +
   telegrafias (D-02/D-03/D-07); correção de `docs/03` e prompts
   06/08/09 (D-01); remover notas de divergência já reconciliadas (D-08).
3. **Motor/Antigravity:** Marco 0 (prompt 00) antes de qualquer promessa
   de fatia; números iniciais de slow-mo para calibrar (D-10).
4. **Chefões tardios:** HP absoluto e progressão do herói estágios 4–5
   seguem PENDENTE nas fichas 100/110/130/140 — fora do portão, não
   bloqueiam a fatia, bloqueiam "implementar chefões" na demo além do
   Guardião.
