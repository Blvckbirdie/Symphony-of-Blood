# O que falta para desenvolver com o Antigravity

Análise do próprio jogo e do que falta nele para a equipe conversar com o
Google Antigravity e desenvolver. Base: `../andamento/ANALISE-ANDAMENTO.md`
e `../docs/pendencias.md` (2026-12-24). Fluxo oficial: Alexsandro dita →
Muses transformam em conceitos/linguagem detalhados neste repositório →
Antigravity constrói as partes efetivas no repo do motor → Muses validam o
retorno contra decisões travadas e critérios de aceite.

Resumo: o desenho está fechado o bastante para começar; o que falta é
**executar o Marco 0** e fechar as decisões e confirmações abaixo. Nenhum
prompt novo precisa ser inventado — os 13 já existem em `../prompts/`.

## Por frente

### Design do jogo (~70%)

- Já existe: estrutura 151 fases/5 estágios, 16 chefões, 45 lacaios
  nomeados, 10 cenários, combate direcional + combo 1,6 s + 4 Slots
  (6 s/0, 8 s/0, 10 s/15 de aura, Ultimate 100), ordem de ensino e mapa
  único de lacaios da fatia vertical.
- Falta: fichas de 36 lacaios dos estágios 2–5; ficha nova dos chefões
  100/110/130/140 (mecânica incompatível) e revisão de 80/90/120.
- Antigravity precisa: nada disso para a fatia vertical; recebe as fichas
  conforme forem criadas, estágio a estágio.

### Narrativa (~45%)

- Já existe: história do Alexsandro (Alaric filho de Drácula e Mary,
  Roderick amigo de infância), elenco nomeado, Drácula 150 / Lúcifer 151.
- Falta decidir (Alexsandro): época/geografia dos heróis; Roderick perdeu
  o pai por causa de Drácula?; Salem da Morgana = reino das bruxas e mesma
  Salem de Mary?; Calenor é a elfa arqueira ou um elfo?; entrada de
  Calenor/Borin; o que são as cinco Auras/fragmentos; destino de Drácula
  na 150; por que Alaric é mais forte que o pai.
- Antigravity precisa: só os diálogos das fases 1–10 fechados para a fatia
  vertical; o resto pode fechar enquanto os estágios são produzidos.

### Arte e animação (~10%)

- Já existe: guia de arte, lista de assets, plano de imagens 4-por-imagem
  (76 sujeitos em 21 imagens), estrutura de referências e agentes de
  design neste repo, direção do Alexsandro: traços de desenho
  animado/anime, foco em animação.
- Falta: a **ficha técnica do conceito estético** que o Alexsandro está
  criando (`../referencias-design/ficha-tecnica/`); nenhum asset final
  produzido; confirmar se o motor suporta animação 2D flipbook.
- Antigravity precisa: referências aprovadas e especificação de animação
  (keyframes/timing) da fatia vertical; sem ficha técnica, arte final não
  começa — placeholder de prova pode começar.

### Dados e ferramentas (~40%)

- Já existe: CSV canônicos, conversor CSV→JSON e validador testados de
  verdade em `../ferramentas/`.
- Falta: migrar os CSV dos IDs antigos (libras, lobo_de_raizes, fraqueza
  a fogo, `.tscn`) para os nomes novos e fundir os dois dialetos de CSV.
- Antigravity precisa: dados migrados antes de consumir qualquer número;
  número herdado é ponto de partida, não cânone.

### Motor — Umbra25D (~85%)

- Já existe: v1.1.0 real no repo privado `Blvckbirdie/umbra25d` (C++23 +
  Vulkan 1.3, ECS, física 120 Hz, Combat2D/EnemyAI/Camera25D, baker
  3D→2.5D, editor CLI, hot-reload C-ABI, 7.625 checks, Linux/Windows).
- Falta confirmar no código (16 itens, 8 bloqueantes): flipbook 2D;
  texto/menus/diálogos/localização; sintaxe `.uscene`; schema de tuning;
  extensibilidade do Combat2D para direcionais/Slots/aura/combo; chefão
  em fases + invocação. Nenhuma API foi inventada além do dossiê.
- Antigravity precisa: executar o **prompt 00** (bootstrap: confirmar
  v1.1.0/commit, build, testes, branch, inventário de APIs reais ×
  dossiê) e reportar o que existe, o que falta e a menor extensão para
  cada lacuna.

### Código do jogo (~0%)

- Já existe: 13 prompts prontos (`../prompts/00–12`), checklist de aceite
  de 57 itens, protótipo HTML de combate aguardando avaliação do
  Alexsandro.
- Falta: **quem opera o Antigravity**, com que acesso ao repo privado do
  motor, e onde a camada de jogo vive na árvore do Umbra25D. É o bloqueio
  nº 1: sem operador, nenhum prompt sai do papel.
- Antigravity recebe: um prompt por vez, na ordem, com aceite verificável
  (build + testes do motor sem regressão + critério da fatia).

### Mobile (~0%)

- Já existe: plano — preparar já (ações semânticas, HUD ancorado,
  orçamentos), port depois da fatia vertical, Android/Vulkan primeiro,
  spike Android no Marco 0.
- Falta decidir: mobile no lançamento ou depois; aparelho de referência.
- Antigravity precisa: só o spike no Marco 0 para medir a lacuna; port
  inteiro é fase posterior.

## Ordem de ataque

1. Alexsandro entrega a ficha técnica estética e decide quem opera o
   Antigravity (acesso ao repo do motor).
2. Prompt 00 no Antigravity: prova do motor + inventário de APIs +
   respostas dos 8 itens bloqueantes + spike Android.
3. Muses validam o retorno do prompt 00 contra o checklist de aceite;
   lacunas viram menor extensão proposta, aprovada antes de codar.
4. Migrar CSV para os IDs novos e fechar diálogos das fases 1–10.
5. Prompts 01–12 em ordem, um retorno validado por vez, até a fatia
   vertical jogável (fases 1–10 + Guardião da Floresta).
6. Playtest da fatia com o Alexsandro; só depois escalar conteúdo
   (estágios 2–5, fichas restantes, arte final em massa, mobile).
