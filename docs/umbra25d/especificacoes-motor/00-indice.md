# Blood Song — Especificações das extensões do motor Umbra25D (Marco 0, issue nº 3)

> **Atualização 2026-12-24 17:44 -03 (decisão final do autor):** o jogo é jogável em **Android, iOS e PC** ("O jogo também pode ser jogado no pc"); PC **não** é só desenvolvimento/teste. Onde este documento diz "spike Android", leia-se spike **Android+iOS + verificação de PC jogável** como caminho crítico do Marco 0: Android via Vulkan, iOS com backend gráfico (Metal ou camada de tradução) confirmado com evidência no bootstrap, sem inventar capacidade do motor, e PC com janela/tela cheia + teclado/gamepad remapeáveis + save + 60 fps. Toque é a entrada primária no mobile (gamepad Bluetooth opcional); teclado/gamepad são primários no PC. Ver `docs/decisoes-2026-12-24/plataforma-mobile.md`.

**Data:** 2026-12-24 · **Fonte única do projeto:** `Blvckbirdie/Symphony-of-Blood` · **Motor:** `Blvckbirdie/umbra25d` (Umbra25D, C++23, Vulkan 1.3, ECS, física 120 Hz)
**Natureza:** só especificação + prompt pronto. **Nenhum código de motor é implementado neste pacote** — quem implementa é o Google Antigravity, no repositório do motor, após o bootstrap.

## Cânone que os três pacotes obedecem (não renegociar)

151 fases em 5 estágios · 5 heróis de nomes reais (Alaric von Kreiger, Roderick Arthurion, Morgana Salem, Calenor Silvanthir, Borin Stonefist) · 45 lacaios (9/estágio) · 16 chefões (Drácula 150 e Lúcifer 151, duas formas) · 10 cenários (2/estágio) · Android, iOS e PC jogáveis (toque primário mobile; teclado/gamepad PC) · arte gótica desenhada à mão, traço Demon Slayer / dark cartoon · fatia vertical fases 1–10 com Alaric · 60 fps · base 1920×1080 responsiva · animação: 1 GIF por movimento casado ao controle, folha de 12 quadros, proporção travada, micromovimentos, hierarquia de 517 GIFs (180 principais + ~112 chefões + 225 lacaios) · controles: botões de toque virtuais configuráveis + gamepad Bluetooth opcional no mobile; teclado/gamepad remapeáveis no PC; ação de poção própria nas três.

## Diagnóstico confirmado no código (retomada/03, com arquivo:linha)

| Lacuna | Evidência resumida |
|---|---|
| (a) Flipbook 2D inexistente | `flipbook` = 0 ocorrências; `SpriteDrawCmd` sem retângulo UV (`include/umbra/rhi/Rhi.hpp:36-46`); Vulkan desenha **um quad por texel gerado em CPU** (`src/rhi/VulkanSwapchain.cpp:2091-2163`) — sprite 512×512 ≈ 26 mil quads/frame/personagem |
| (b) Texto/UI/menus/localização | Só fonte bitmap 5×7 maiúscula ASCII, sem acentos (`src/rhi/HudRenderer.cpp:221-368`); `menu`/`dialogue`/`localization` = 0; overlay RGBA8 tela cheia rasterizado em CPU e enviado inteiro à GPU todo frame (~8,3 MB/frame em 1080p) |
| (c) Mobile inteiro ausente | `Android`/`touch`/`GameActivity`/`AAudio` = 0; sem ciclo de vida, sem empacotamento; Vulkan 1.3 + Dynamic Rendering + Synchronization2 + HDR RGBA16F define piso alto de aparelho |

## Regras fechadas (valem para os três pacotes)

1. **Bootstrap e inventário de APIs reais antes de qualquer gameplay** — cada pacote começa confirmando no código o que o inventário afirma; divergência é registrada, nunca corrigida em silêncio (incl. versão CMake 1.1.1 × cânone 1.1.0 e commit-base).
2. **Spike mínimo no Marco 0 nas três plataformas** (mobile Android+iOS + verificação de PC jogável), com critérios escritos antes de rodar (pacote 03); PC verde não valida mobile, e vice-versa.
3. **`ctest` sem regressão é bloqueante:** total de checks ≥ **7.625** (número alegado no README, a reverificar no bootstrap; se o total real diferir, o piso passa a ser o total real registrado, e ele só pode subir). Toda API nova nasce com teste.
4. **Menor extensão possível**, atrás das costuras existentes (`art`, `rhi`, `platform`, `audio`), sem framework genérico, sem reescrever o motor.
5. Arte placeholder já no **formato final** (atlas+sidecar, fonte-atlas, strings por chave) para não refazer pipeline.
6. Retorno do Antigravity é conferido contra o cânone e contra estes critérios antes de escalar; produção em escala só após o portão da fatia vertical 1–10.

## Pacotes

| # | Arquivo | Lacuna | Portão de saída |
|---|---|---|---|
| 01 | `01-flipbook-2d.md` | Flipbook 2D (spritesheets/GIF→frames, atlas, timing, dano localizado, orçamento 60 fps) | Sprite à mão animado em tela a 60 fps, 6 vértices/sprite |
| 02 | `02-texto-ui-localizacao.md` | Texto/UI/menus/diálogos/localização pt-BR com acentos, HUD, botões de toque ≥64 px | Menu + diálogo pt-BR acentuados, navegáveis sem mouse |
| 03 | `03-spike-mobile-android.md` | Spike Android+iOS + PC jogável (critérios prévios, aparelhos/PC de referência PENDENTES, piso Vulkan 1.3) | Critérios julgados em hardware real nas três plataformas + decisão de piso registrada |

**Ordem:** bootstrap comum → 01 e 02 (podem andar em paralelo, compartilham o quad texturizado) → 03 assim que houver recorte mínimo (personagem flipbook + HUD com texto). Se o spike falhar, a fatia vertical não começa até o autor decidir o caminho — é para isso que ele está no Marco 0.

## Pendências do autor (não bloqueiam escrever a especificação; bloqueiam executar partes)

- **Aparelhos de referência Android/iOS e PC de referência** para o spike (modelo, SO, GPU) e piso mínimo aceitável se Vulkan 1.3 excluir hardware fraco — marcados **PENDENTES** no pacote 03 (em resolução nesta rodada).
- **Fonte gótica licenciada** (título × leitura) — pacote 02 usa placeholder licenciado pelo mesmo pipeline até a escolha.
- **Grau de sangue/ferida em tela** do dano localizado — pacote 01 especifica o mecanismo; o teto visual é decisão do autor antes da produção em escala.
- iOS entra no lançamento junto com Android e PC (decisão final 2026-12-24); backend iOS (Metal/camada de tradução) confirmado com evidência no bootstrap, sem inventar capacidade.
- Destino de `games/umbra_descent/` (referência descartável × base a auditar × fora do build padrão) — não reaproveitar sem auditoria contra o cânone.
