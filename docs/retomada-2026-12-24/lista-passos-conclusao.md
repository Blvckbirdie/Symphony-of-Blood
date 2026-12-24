# Blood Song — Lista de passos até a conclusão

> Análise consolidada da retomada de 2026-12-24, a partir da leitura integral dos
> repositórios Blvckbirdie/Symphony-of-Blood (95 arquivos) e Blvckbirdie/umbra25d
> (129 arquivos) e dos testes executáveis rodados neste lado. Cânone travado:
> Umbra25D Engine v1.1.0 como motor (substituto de Godot/Unity), Android, iOS e PC jogáveis (decisão final do autor 2026-12-24 17:44 -03; toque primário mobile, teclado/gamepad PC),
> arte gótica à mão, 151 fases, 5 heróis de nomes reais, 45 lacaios, 10 cenários,
> 16 chefões (Drácula 150 e Lúcifer 151, duas formas), fatia vertical 1–10 com Alaric.
> Propostas estão marcadas como propostas; nada aqui decide pelo autor.

## Diagnóstico em uma página

**Funciona (testado):** pipeline CSV→JSON (`ferramentas/csv_para_umbra.py dados`
exit 0, 0 erros, 5 JSON gerados; exemplo quebrado reprova com os 8 erros plantados);
`animacao-lab` 16/16 testes; ECS, física 120 Hz, Combat2D, EnemyAI, câmera, áudio
desktop, save CRC32 e hot-reload existem no Umbra25D; há uma demonstração do motor
(`games/umbra_descent/`, campanha/combate/dark cartoon de prova) já auditada;
segundo o autor (2026-12-24), no Antigravity só foi criado o motor — a
implementação do Blood Song ainda está por fazer.

**Falta:** flipbook 2D, texto/UI/menus/localização e mobile inteiro no motor;
dados além da fatia vertical (heróis 1/5 com números, lacaios 7/45, chefões 1/16,
fases 10/151); assets no repositório (zero imagens; GIFs com a M, pausado);
ficha técnica estética do autor; implementação do jogo sobre o motor.

**Errado:** CSVs, prompts e ferramentas ainda no cânone antigo (Libras e elenco
antigo, cenas .tscn, fraqueza a fogo, esquemas de 35 inimigos); remapeamento trocou
nome sem redesenhar comportamento de 4 lacaios; código do motor com 8 chefões de
nomes inventados; `andamento/` desatualizado; meta de 200–300 hits incompatível
com HP/dano atuais da fatia (decisão do autor).

**Modificar:** ver passos abaixo. Ordem por dependência; portão da fatia vertical
antes de qualquer produção em escala.

## Passos

### Marco 0 — Fundação (antes de gameplay novo)
1. **Auditar a demonstração do motor** (`games/umbra_descent`) — issue 1, feito:
   inventário do que a prova do motor contém e do que a implementação do
   Blood Song precisa construir (checklist C-01…C-16 em
   `validacao-umbra-descent.md`). Não é GDD/demo do jogo; o jogo se constrói
   sobre o Umbra25D a partir do pacote, respeitando o portão da fatia.
2. **Inventário e extensões mínimas do motor** — issue 3: flipbook orientado a
   dados (atlas+sidecar, quad texturizado com uv_rect), fonte-atlas pt-BR + UI
   enxuta + strings por chave. Dono: Antigravity, especificação Amy/M.
   Aceite: sprite à mão animado em tela a 60 fps; menu/diálogo pt-BR com acentos.
3. **Spike Android+iOS + verificação de PC jogável** — issue 7: aparelhos de
   referência Android/iOS e PC de referência (autor decide; em resolução nesta
   rodada), piso Vulkan 1.3 medido, multitouch, suspender/retomar, save;
   no PC: janela/tela cheia, teclado/gamepad remapeáveis, alt-tab, 60 fps.
   Dono: Antigravity. Aceite: critérios escritos antes (60 fps/10 min,
   3 toques, 10× resume no mobile; PC jogável fora do ambiente de
   desenvolvimento). Uma plataforma não valida a outra.
4. **Migrar dados e ferramentas ao cânone** — issue 4: CSVs com nomes reais,
   comportamentos redesenhados dos 4 lacaios, esquemas 45/16, prompts corrigidos.
   Dono: Amy/M. Aceite: pipeline exit 0 sem IDs antigos; validador aprova o cânone novo.
5. **Ficha técnica estética** — issue 2: autor dita, agentes estruturam.
   Aceite: ficha preenchida e consumível pelos agentes de design.

### Marco 1 — Combate jogável
6. Herói Alaric jogável no Umbra25D (movimento Castlevania, combate direcional,
   slots, poções, HUD) com flipbook da fatia. Dono: Antigravity. Aceite: prompt
   03–05 corrigidos executados e validados; decisão do autor sobre 200–300 hits × HP.
7. Playtest de feel com o autor (velocidade/peso/dificuldade) e ajuste de números.

### Marco 2 — Fatia vertical 1–10 (portão)
8. Fases 1–10 completas (ondas, checkpoints, Guardião 65/35% invocando Galho-Vivo),
   áudio P0, menus e save — issue 5. Dono: Antigravity + agentes.
   **Portão:** playtest aceito pelo autor antes de escalar. Sem portão, não há Marco 3.

### Marco 3 — Estágio 1 completo e sistemas
9. Fases 11–30, Senhor da Floresta, desbloqueios, customização de slots,
   progressão/economia (se o autor aprovar), acessibilidade e localização.
10. Arte da fatia e do estágio: concepts 4-por-imagem, GIFs revisados (pacote da M
    quando voltar), cenários 1–2 com textura viva — issues 6 e 9.

### Marco 4 — Estágios 2 a 5
11. Conteúdo em escala só após o portão: 36 lacaios restantes com ficha, chefões
    40–140 (fichas 100/110/130/140 já propostas), cenários 3–10, heróis 2–5 jogáveis
    conforme entrada narrativa aprovada (issue 8).
12. Decisões narrativas do autor (issue 8) aplicadas a diálogos, áudio e chefões finais.

### Marco 5 — Final e lançamento
13. Drácula 150 e Lúcifer 151 (duas formas), desfecho conforme proposta aprovada.
14. Builds finais completas nas três plataformas jogáveis (Android, iOS e
    PC/Windows), performance 60 fps, QA final, lojas/distribuição e lançamento.

## Bloqueios e donos
- **Autor:** ficha estética, aparelhos/PC de referência, propostas da issue 8, decisão
  200–300 hits × HP, playtests e portões.
- **M (pausada no limite):** pacote de GIFs/PNGs, conferências, lacaios restantes.
- **Antigravity:** extensões do motor e implementação do jogo (fatia primeiro).
- **Amy/agentes:** especificações, dados, validação, PRs e esta lista.

## Atualização — consolidação aplicada em 2026-12-24

Por autorização do autor (“Aplique essa sequência, essas ideias de
consolidação”), o Pacote 0 foi executado:

- **PR da migração CSV aberta e mergeada como PR #18** (branch
  `retomada/migracao-csv-issue-4`): dados/ferramentas ao cânone + hits×HP.
- **PRs #10–#17 mergeadas** na ordem 10, 11, 12, 13, 14, 15, 18 (migração),
  17, 16 — sem conflitos de arquivo (todas adicionavam arquivos distintos;
  migração antes da proposta de dados além da fatia, que segue em
  `docs/propostas/dados-alem-da-fatia/` aguardando promoção pós-portão).
  A fonte única (Symphony-of-Blood, main) está no cânone novo.
- **Pacote objetivo de prompts para o Antigravity** montado em
  `pacote-prompts-antigravity.md` (Pacote 0 → Marco 0 → Marco 1 → Marco 2 →
  portão do autor → escala), proposto ao repo.
- **Assets/manifesto reconciliados** em `assets-fatia-manifesto.md`: manifesto
  452 GIFs (principais 180/180, chefões 112/112, lacaios 160/225, faltam 65);
  fatia vertical = 63 GIFs relatados (Alaric 20, 7 lacaios ×5, Guardião 8),
  mas **0 binários acessíveis deste lado/repo** — subir ao Symphony-of-Blood
  é o passo que falta (M/autor).
- Marco 0 passo 4 (migração) e passo 5 (ficha estética, via documentos do
  jogo) estão **feitos**; hits×HP decidido sob delegação e aplicado.
- Pendências do autor que seguem sem invenção: aparelho Android/piso Vulkan,
  grau de sangue em tela, fontes licenciadas (placeholder), propostas da
  issue 8, fraquezas por aura, desbloqueio/kits dos heróis 2–5, portão da
  fatia vertical.
- Próximo dono: **Antigravity**, Marco 0 (bootstrap, flipbook, texto/UI,
  spike mobile quando houver aparelho), seguindo o pacote de prompts.


## Atualização — decisões delegadas em 2026-12-24

- **Plataforma (à época): mobile Android e iOS** — supersedido pela
  plataforma final abaixo (PC também jogável).
- **Fechados sob delegação do autor:** grau de sangue, fontes (OFL-1.1),
  narrativa da issue 8 e critérios do portão da fatia — documentos em
  `docs/decisoes-2026-12-24/`. Saem da lista de pendências do autor.
- **Restam pendentes de verdade:** aparelhos de referência Android/iOS
  (autor), binários/65 GIFs de lacaios (M), fraquezas por aura,
  desbloqueio fino dos heróis 2–5, progressão/economia e calibragem
  slow-mo/hitstop no playtest. Próximo dono: Antigravity pelo pacote de
  prompts (Marco 0), parando no portão da fatia.

## Atualização — plataforma final + pendências em resolução (2026-12-24 17:44 -03)

Ordem do autor: "O jogo também pode ser jogado no pc. Calcule e resolva
as pendências citadas por você. E de continuidade a geração dos gifs
que faltam."

- **Plataforma final: Android, iOS e PC jogáveis.** PC é plataforma de
  lançamento/jogável, não só desenvolvimento/teste. Toque primário no
  mobile (gamepad Bluetooth opcional); teclado/gamepad remapeáveis no
  PC (mouse opcional só em menus). Mesmo conteúdo/números/save nas
  três; orçamento mobile é o piso. Spike do Marco 0, portão da fatia
  (build nas três), orçamentos, pacote de prompts e ficha estética
  atualizados neste pacote. Texto-chave em
  `docs/decisoes-2026-12-24/plataforma-mobile.md`.
- **Subida do pacote:** os 12 arquivos atualizados vão ao
  Symphony-of-Blood (fonte única) por PR + merge se limpo; bloqueio de
  aprovação, se houver, fica registrado sem retry infinito.

### Pendências — estado nesta rodada (nada removido sem resolução)

| Pendência | Estado |
|---|---|
| Aparelhos de referência Android/iOS + PC de referência / piso Vulkan | **Resolvida sob delegação** — `docs/decisoes-2026-12-24/pendencias-resolvidas/` |
| Fraquezas por aura | **Resolvida sob delegação** — `docs/decisoes-2026-12-24/pendencias-resolvidas/` |
| Entrada/desbloqueio e kits dos heróis 2–5 | **Resolvida sob delegação** — `docs/decisoes-2026-12-24/pendencias-resolvidas/` |
| Progressão/economia | **Resolvida sob delegação** — `docs/decisoes-2026-12-24/pendencias-resolvidas/` |
| Slow-mo/hitstop (calibragem final no playtest) | **Resolvida sob delegação** — `docs/decisoes-2026-12-24/pendencias-resolvidas/` |
| GIFs que faltam (65 de lacaios: 20 Estágio 4 + 45 Estágio 5; 452/517 relatados) + binários acessíveis | Aberto — continuidade com a M pelo manifesto; rascunhos locais não contam como finais |
| Portão da fatia vertical 1–10 (veredito do autor no playtest) | Aberto — critérios fechados, veredito é do autor |
| Implementação no Umbra25D (Antigravity, Marco 0 → fatia) | Aberto — próximo dono após a subida do pacote |

Próximo dono: **Antigravity**, Marco 0 (bootstrap, flipbook, texto/UI,
spike Android+iOS + PC jogável quando houver aparelhos/PC de
referência), seguindo o pacote de prompts e parando no portão da fatia.
