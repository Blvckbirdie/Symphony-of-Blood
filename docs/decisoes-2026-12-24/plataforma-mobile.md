# Blood Song — plataforma final: Android, iOS e PC jogáveis

> **Decisão final do autor em 2026-12-24 17:44 -03:** "O jogo também
> pode ser jogado no pc." **Android, iOS E PC são plataformas jogáveis
> e de lançamento do Blood Song.** O PC **não** é só ambiente de
> desenvolvimento/teste: a build de PC é produto, com o mesmo conteúdo,
> números e critérios de aceite das builds mobile. Esta decisão
> substitui a leitura anterior "mobile Android e iOS; PC só
> desenvolvimento/teste" onde ela constar. (O nome deste arquivo,
> `plataforma-mobile.md`, é histórico e mantido para não quebrar os
> links que apontam para ele.)

## Texto-chave da plataforma final

**Blood Song é jogável em Android, iOS e PC. No mobile, o toque é a
entrada primária (botões virtuais configuráveis, multitouch) e o
gamepad Bluetooth é opcional, nunca requisito. No PC, teclado e
gamepad são as entradas primárias (remapeáveis; mouse opcional só em
menus, nunca exigido em combate). As três plataformas rodam o mesmo
jogo — mesmas 151 fases, números, save e critérios — a 60 fps, sobre
o Umbra25D v1.1.0; diferença entre plataformas é só empacotamento,
entrada, janela/tela e otimização.**

## Consequências para o design e para o Antigravity

1. **Spike do Marco 0 cobre as três plataformas, sem uma substituir a
   outra:** spike mobile Android (Vulkan) + iOS (backend gráfico a
   confirmar no bootstrap — Metal direto ou camada de tradução tipo
   MoltenVK; o motor hoje é Vulkan 1.3 em Linux/Windows e **não** se
   inventa capacidade: o Prompt 1/bootstrap confirma o caminho iOS
   com evidência antes de qualquer promessa de prazo) **e** verificação
   de PC jogável (build de PC executável fora do ambiente de
   desenvolvimento, janela redimensionável + tela cheia, teclado e
   gamepad remapeáveis, save persistente, 60 fps). PC verde não valida
   mobile; mobile verde não dispensa o aceite de PC.
2. **Entrada por plataforma, ações semânticas únicas:** as mesmas ações
   (mover, pular, atacar direcional, esquivar, Slots 1–4, poção em
   ação própria, pausa, confirmar/cancelar) são produzidas por toque
   multitouch no mobile e por teclado/gamepad no PC; gamepad
   Bluetooth é opcional no mobile. Ícones/prompt de controle trocam
   conforme o dispositivo em uso. Gameplay nunca lê dedo/tecla/GLFW
   direto. No mobile: botões virtuais configuráveis (tamanho,
   opacidade, espelhamento), multitouch simultâneo (mover + atacar +
   esquivar), áreas seguras (notch/dynamic island, gestos do sistema),
   paisagem obrigatória. No PC: remapeamento de teclado/gamepad
   persistido, navegação completa de menus sem mouse, foco visível.
3. **Orçamentos valem desde a fatia vertical, nas três plataformas:**
   60 fps nos aparelhos/PC de referência, base 1920×1080 responsiva
   (mobile ~19,5:9 com áreas seguras; PC janela/tela cheia em 16:9 e
   proporções vizinhas sem deformar o jogável nem esconder HUD),
   atlas ≤2048×2048, partículas de ambiente ≤150 simultâneas, memória
   e tamanho de pacote sob teto definido no spike/portão. O orçamento
   mobile é o piso de conteúdo: o PC não ganha conteúdo exclusivo nem
   o mobile perde conteúdo — qualidade visual pode escalar, o jogo é
   o mesmo. Suspensão/retomada e interrupções no mobile (ligação,
   notificação) e alt-tab/minimizar no PC sem perder progresso; save
   local persistente nas três.
4. **Piso gráfico:** Android exige Vulkan (o motor pede 1.3 — piso
   alto, a medir no spike; se o piso excluir aparelhos demais,
   reportar com números antes de baixar requisito). iOS: piso
   equivalente a definir no bootstrap conforme o backend escolhido.
   PC: piso a declarar a partir do que o motor já exige (Vulkan 1.3)
   medido na verificação do Marco 0 — sem inventar suporte a hardware
   que o motor não alcança.
5. **Lojas e conformidade** (Marco 5, mas o design já nasce ciente):
   classificação etária coerente com o grau de sangue decidido,
   privacidade/coleta mínima, compras apenas se o autor decidir —
   nada disso é inventado pela implementação. Vale para lojas mobile
   e distribuição em PC.

## Aparelhos/PC de referência — proposta (decisão final do autor)

Continua pendência do autor nomear os aparelhos físicos de teste e o
PC de referência. Faixa mínima razoável proposta para o spike e para
o portão da fatia:

- **Android**: aparelho intermediário recente com Vulkan 1.3 reportado
  pelo driver, 6 GB de RAM ou mais, tela 1080p+ em paisagem.
- **iOS**: iPhone com chip A14 ou superior (faixa que sustenta 60 fps
  em 2.5D com folga e ainda é comum na base instalada).
- **PC**: máquina intermediária atual com GPU Vulkan 1.3, 1080p,
  teclado e um gamepad para o aceite de entrada; modelo/GPU/SO
  registrados no relatório do spike e do portão.

Emulador/simulador **não** valida spike nem portão mobile: desempenho,
toque e temperatura só contam em aparelho real. Sem aparelho nomeado,
o spike mobile faz o bootstrap e para, registrando a pendência — como
já estava no pacote de prompts (P-A1, agora Android + iOS + PC de
referência). A verificação de PC jogável não depende dos aparelhos
mobile e não pode ser usada para declarar o spike mobile aprovado.
