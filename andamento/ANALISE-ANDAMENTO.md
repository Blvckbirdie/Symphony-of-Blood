# Blood Song — análise do andamento da criação

Data: 2026-12-24 (America/Sao_Paulo). Base: pacote condensado deste
repositório (`Blvckbirdie/Symphony-of-Blood`, 68 arquivos, commit `c3eaaee`),
motor `Blvckbirdie/umbra25d` v1.1.0 e decisões/pendências registradas em
`docs/decisoes.md` e `docs/pendencias.md`.

## Resumo executivo

O Blood Song hoje é um **projeto muito bem desenhado e ainda não
construído**. Em dois dias (23–24/12) a equipe fechou o desenho do jogo
inteiro, reconciliou as divergências entre documentos, trocou o motor-alvo
para o Umbra25D e deixou 13 prompts prontos para o Antigravity executar.
Mas **nenhuma linha de código do jogo existe ainda**: o Marco 0
(bootstrap/prova do motor) não foi executado, e tudo que vem depois dele —
fatia vertical jogável, arte final, áudio, mobile — está por fazer.

Estimativa honesta por frente (trabalho feito ÷ trabalho total da frente):

| Frente | % | Leitura |
|---|---|---|
| Design do jogo | ~70% | Estrutura, combate, progressão e fatia vertical desenhados e reconciliados; faltam fichas de 36 lacaios dos estágios 2–5 e de 4 chefões |
| Narrativa | ~45% | História do Alexsandro e elenco fechados; mecanismo das auras/fragmentos, destino de Drácula e diálogos finais em aberto |
| Arte | ~10% | Guia de estilo, lista de assets e plano de imagens 4-por-imagem prontos; nenhum asset final produzido |
| Dados e ferramentas | ~40% | CSV + conversor/validador testados; CSV ainda com IDs antigos, a migrar |
| Motor (Umbra25D) | ~85% | v1.1.0 real e testado (121 arquivos, 7.625 checks, Linux/Windows); faltam confirmações e extensões para o jogo |
| Código do jogo | ~0% | Não começou; prompts prontos, Marco 0 não executado |
| Mobile | ~0% | Motor sem suporte mobile; só há plano (spike Android no Marco 0) |

No conjunto, o jogo está em torno de **15% do caminho até um lançamento
PC + mobile** — e quase tudo isso é desenho. Isso não é mau: o desenho
fechado é exatamente o que permite ao Antigravity construir sem inventar.
Mas é importante não confundir "pacote completo" com "jogo andando".

## O que está pronto

- **Motor real:** Umbra25D v1.1.0 no repositório privado
  `Blvckbirdie/umbra25d` — C++23 + Vulkan 1.3, ECS, física determinística
  120 Hz, Combat2D/EnemyAI/Camera25D, baker glTF 3D→2.5D, editor CLI,
  hot-reload C-ABI, 7.625 checks passando, CI verde, Linux e Windows.
- **Design fechado:** hack and slash 2D gótico à mão; 151 fases em
  5 estágios de 30; 16 chefões (x10/x20/x30, humano na 30 dos estágios
  1–4, Anjo Caído 130, Besta Primordial 140, Drácula 150 e Lúcifer 151,
  ambos com duas formas); 45 lacaios nomeados (9 por estágio); 10 cenários
  (2 por estágio, variações de iluminação/trevas); combate direcional +
  combo 1,6 s + 4 Slots (6 s/0, 8 s/0, 10 s/15 de aura, Ultimate 100);
  ordem de ensino das fases 1–8 e mapa único de lacaios da fatia vertical.
- **Elenco e história:** 5 heróis nomeados com origem, aura, arma e estilo
  (Alaric von Kreiger, Roderick Arthurion, Morgana Salem, Calenor
  Silvanthir, Borin Stonefist); história do Alexsandro registrada (Alaric
  filho de Drácula e Mary, Roderick amigo de infância) e fusão com o
  desenho anterior em grande parte confirmada pelas fichas.
- **Pacote para construir:** documentos 01–05 reconciliados para o
  Umbra25D (sem resíduo de Godot), reconciliação completa em
  `docs/umbra25d/`, 13 prompts do Antigravity (00 bootstrap/inventário de
  APIs até 12 polimento/builds), checklist de aceite com 57 itens
  (contagem de testes do motor como bloqueante) e este repositório como
  fonte única, para economizar tokens de conversa.
- **Ferramentas testadas:** conversor CSV→JSON do motor e validador de
  pacote rodando de verdade (exemplo ok gera os 5 JSON de forma
  idempotente; exemplo quebrado é reprovado sem escrever nada).

## O que está em andamento

- **Nada em construção neste momento.** O trabalho ativo parou na fronteira
  entre desenho e código: o próximo passo físico (executar o prompt 00 no
  Antigravity sobre o repositório do motor) ainda não foi dado.
- Protótipo HTML de combate (1 minuto, lado dono) aguardando avaliação do
  Alexsandro — o retorno vira parâmetro oficial de sensação de combate.
- Migração dos CSV para os IDs novos e fusão dos dois dialetos de CSV:
  identificada, não executada.

## Bloqueios

1. **Quem opera o Antigravity e com que acesso ao repo privado do motor**
   (`docs/pendencias.md` item 9). Sem isso, o Marco 0 não roda e nenhum
   prompt sai do papel. É o bloqueio número um.
2. **16 itens a confirmar no código do motor, 8 bloqueantes para a fatia
   vertical** — só o prompt 00 (inventário de APIs reais) resolve. Nenhuma
   API foi inventada além do dossiê, de propósito.
3. **Decisões narrativas do Alexsandro** que travam diálogos e abertura:
   mecanismo das cinco Auras/fragmentos, destino de Drácula na 150,
   época/geografia dos heróis, Salem da Morgana × Salem da Mary, entrada
   de Calenor/Borin. Não travam o Marco 0 nem o combate, mas travam o
   fechamento da narrativa.

## Riscos

- **Animação 2D flipbook não citada no dossiê do motor.** A arte à mão do
  jogo depende disso; se o Umbra25D não tiver flipbook, é extensão nova no
  motor ou mudança de pipeline de arte. Risco técnico mais sério da fatia
  vertical.
- **Texto/menus/diálogos/localização não descritos no motor.** HUD existe;
  sistema de texto e menus, não confirmado. Afeta menus, diálogos e
  acessibilidade desde a fatia vertical.
- **Lacuna mobile inteira.** O motor roda Linux/Windows; a meta é
  PC + mobile. O plano (preparar já com ações semânticas/HUD ancorado,
  spike Android no Marco 0, port pós-fatia, Android/Vulkan primeiro) é
  razoável, mas port de plataforma é trabalho grande e ainda não medido.
- **CSV com IDs antigos** (libras, lobo_de_raizes, fraqueza a fogo do
  Guardião, cenas `.tscn`). Se o Antigravity consumir os dados antes da
  migração, o jogo nasce com nomes e regras supersedidos. Mitigação: o
  prompt 02 trata dos dados canônicos, mas a migração precisa acontecer
  antes ou dentro dele, conferida.
- **Escopo total grande:** 151 fases, 45 lacaios, 16 chefões, 5 heróis
  jogáveis. O desenho modular (10 cenários, kits) ajuda, mas o conteúdo
  pós-fatia-vertical é a maior parte do trabalho e ainda não tem estimativa
  de produção.
- **Dependência de um único construtor (Antigravity) sem retorno validado
  ainda.** O fluxo Muses→prompts→Antigravity→validação só se prova quando o
  primeiro retorno passar pelo checklist de aceite.

## Próximos passos ordenados

1. **Decidir quem opera o Antigravity** e garantir o acesso dele ao
   `Blvckbirdie/umbra25d` (e a este repositório).
2. **Executar o prompt 00** (bootstrap: confirmar v1.1.0/build/`ctest`,
   branch de trabalho, inventário de APIs reais × dossiê, spike Android) e
   validar o retorno contra o checklist — isso destrava ou expõe os
   bloqueios de flipbook/texto/mobile com fato, não com opinião.
3. **Migrar os CSV** para os IDs das fichas e fundir os dialetos, com o
   validador verde, antes de gerar dados do jogo.
4. **Alexsandro avaliar o protótipo HTML** e fechar as decisões narrativas
   que travam abertura/diálogos (auras/fragmentos e destino de Drácula
   primeiro).
5. **Rodar os prompts 01–12 da fatia vertical** (fases 1–10 + Guardião da
   Floresta), um retorno validado por vez, sem pular o aceite.
6. **Travar estilo de arte e gerar as primeiras imagens 4-por-imagem**
   (heróis e lacaios do Estágio 1) em paralelo ao código, para a fatia
   não nascer com placeholder definitivo.
7. Só depois da fatia vertical aceita: escalar conteúdo (estágios 2–5,
   fichas restantes, chefões 100/110/130/140) e o port mobile.

## A decisão mais importante agora

**Quem opera o Antigravity, com acesso ao repositório do motor.** Todo o
resto — desenho, prompts, dados, checklist — já está pronto esperando essa
peça. Com ela, o Marco 0 roda e o projeto sai do papel; sem ela, o Blood
Song continua sendo um excelente pacote de documentos.
