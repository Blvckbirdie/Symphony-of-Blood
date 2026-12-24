# Blood Song — Programação Umbra25D: inventário, lacunas e sequência

**Frente:** programação/motor · **Marco:** 0 (bootstrap + spike mobile) → fatia vertical fases 1–10
**Cânone aplicado:** Umbra25D Engine v1.1.0, motor próprio ECS C++ (substituto de Godot/Unity); PC + mobile; arte gótica à mão exige flipbook 2D; texto/menus/diálogos/localização necessários; bootstrap e inventário de APIs antes de gameplay; `ctest` sem regressão bloqueante; spike mobile no Marco 0.
**Método:** leitura estática de `repos/umbra` (`include/`, `src/`, `modules/`, `apps/`, `games/`, `shaders/`, `cmake/`, `tests/`, README, CHANGELOG, CMake) e de `repos/symphony/docs/umbra25d/` + `repos/symphony/prompts/`. **Nada foi compilado** (instrução da tarefa) e nenhum clone/GitHub foi alterado; números de testes/benchmark citados do README são alegações do repo, não reverificação. Caminhos abaixo são relativos a `repos/umbra/`, salvo indicação contrária. Issue 3 = este inventário; issue 7 = plano mobile (§4).

## Veredito em uma página

O Umbra25D é um núcleo desktop real e aproveitável (ECS, física 2D 120 Hz, combate, IA simples, câmera, áudio, save, hot-reload, Vulkan 1.3 + backend software), **mas não é ainda um motor para o Blood Song como desenhado**. Três lacunas são bloqueantes e nenhuma é contornável com "uso criativo" do que existe:

1. **Flipbook 2D: ausente.** Há sprite estático multi-camada e animação 3D esqueletal (glTF+LBS) com baker 3D→sheet; não há clip 2D, atlas animado, player de animação nem retângulo UV no comando de desenho. Pior: no Vulkan, sprite é desenhado como **um quad por texel gerado em CPU** — inviável para arte à mão em tamanho de jogo, no PC e sobretudo no mobile.
2. **Texto/UI/menus/diálogos/localização: ausentes como sistema.** Existe só uma fonte bitmap 5×7 maiúscula, sem acentos, embutida no HUD/editor, rasterizada em CPU num overlay RGBA8 de tela cheia enviado à GPU a cada frame. Não há fonte real, layout, foco/navegação, caixa de diálogo nem tabela de strings.
3. **Mobile: ausente por inteiro.** Zero Android/iOS/toque/ciclo de vida/áudio mobile/empacotamento. E o requisito atual de render (Vulkan 1.3 + Dynamic Rendering + Synchronization2, HDR RGBA16F) é um risco de piso de aparelho que o spike do Marco 0 precisa medir antes de qualquer promessa.

O resto (áudio desktop, save, hot-reload, ECS/combate/IA/câmera) existe e serve de base, com ressalvas de escala listadas no inventário. A sequência correta é: **bootstrap/inventário → três extensões mínimas (flipbook texturizado, texto/UI, plataforma mobile via spike) → só então gameplay da fatia**. Começar gameplay antes disso reproduz o erro que o prompt 00 do Symphony já tentava evitar.

---

## 1. (a) Inventário confirmado / parcial / ausente, com evidência

Legenda: ✅ confirmado no código · 🟡 parcial (existe, não basta) · ❌ ausente (busca textual = 0 ocorrências onde indicado).

### 1.0 Estado do clone × cânone

| Item | Estado | Evidência |
|---|---|---|
| Versão | 🟡 Divergente: CMake declara **1.1.1**, cânone/dossiê é **1.1.0**; CHANGELOG para em `[1.1.0] - 2026-12-23` com `[Unreleased]` vazio | `CMakeLists.txt:4`; `CHANGELOG.md:7-9` |
| Commit | Clone em `044e40d` ("Umbra: Descida ao Abismo v0.1 (151 Phases, 10 Biomes, 16 Bosses…) (#12)"), branch `main`, sem tags locais — não é o commit do dossiê citado no Symphony (`413127e`) | `git log`/`git tag` do clone; `repos/symphony/prompts/00-bootstrap-inventario-apis.md` §2 |
| Jogo embutido | 🟡 Existe `games/umbra_descent/` (campanha 151 fases/16 chefões/Lúcifer na 151, combate próprio, renderer "dark cartoon"), ligado ao build por padrão. É material de referência, **não** é a camada de jogo do Blood Song e não foi auditado contra o cânone (heróis, lacaios, valores) | `games/umbra_descent/include/descent/CampaignData.hpp:12-64`; `CMakeLists.txt:180-217` |
| Build/presets | ✅ CMake 3.28 + Ninja, presets `debug`, `debug-asan`, `profile`, `release`; backends opcionais AUTO/ON/OFF (Vulkan, SDL_GPU, GLFW, ALSA, Ogg, ImGui); editor isolável `UMBRA_WITH_EDITOR` | `CMakePresets.json`; `cmake/Backends.cmake`; `CMakeLists.txt:9-16` |
| Testes | 🟡 Suíte única `tests/test_main.cpp` (3.057 linhas, ~34 funções `test_*`) + `games/umbra_descent/tests/descent_tests.cpp`; README alega 7.625 checks/0 falhas. **Não reverificado** (sem compilar). CI cobre Linux GCC/Clang/ASan, Windows MSVC, build sem editor | `tests/test_main.cpp` (main no fim do arquivo); `README.md` §Benchmarks; `.github/workflows/ci.yml` |
| Shaders | 🟡 21 GLSL em `shaders/`, mas só os 10 `vk_*` são carregados em runtime; os 11 restantes (`gbuffer_sprite25d`, `gbuffer_skinned3d`, `deferred_lighting25d`, `bloom_kawase`, `tonemap_aces`, `parallax_backdrop`, `fog_and_slash`) compilam para SPIR-V e nunca são usados | `src/rhi/VulkanBackend.cpp:1369-1376`; `src/rhi/VulkanSwapchain.cpp:781-788,1097-1098`; `cmake/Shaders.cmake` |

### 1.1 Animação flipbook / sprites 2D — ❌ bloqueante

| Item | Estado | Evidência |
|---|---|---|
| Flipbook/clip 2D (quadros, fps, loop, eventos) | ❌ Ausente. Busca por `flipbook` em todo o código: **0 arquivos** | busca textual em `include/ src/ apps/ games/ modules/ tests/ shaders/` |
| Sprite 2D estático | ✅ `MultiLayerSprite25D` (albedo/normal/DRMO/emissive como vetores CPU), amostragem nearest, fábricas procedurais (herói, pilar, 2 inimigos) com `anim_phase`/`telegraph` como parâmetro de desenho procedural — não é animação por quadros | `include/umbra/art/Art25D.hpp:53-97` |
| Carregar sprite de PNG (arte à mão) | 🟡 `PngCodec` zero-deps carrega PNG RGBA8 e monta sprite multi-camada (albedo obrigatório, demais camadas opcionais com padrão neutro). Serve para **um** quadro; não há atlas, grade, metadados de quadro, pivô ou socket vindos de arquivo de arte 2D | `include/umbra/assets/PngCodec.hpp:13-54`; `src/assets/PngCodec.cpp:924-1021` |
| Sheet/atlas | 🟡 Só como **saída do baker 3D**: `BakedSpriteSheet25D` é uma tira horizontal de quadros assados de um clip glTF, com `extract_frame` que **copia** o quadro para um sprite novo. Nenhum caminho de runtime toca essa tira como animação; uso real é só no CLI do baker e em teste | `include/umbra/art/Baker3Dto25D.hpp:25-60`; `src/art/Baker3Dto25D.cpp:375-483`; `apps/baker/main.cpp:174,196`; `tests/test_main.cpp:1456-1463` |
| Animação esqueletal 3D | ✅ glTF 2.0/GLB zero-deps com clips, `SkinnedAnimator` (evaluate/blend/bind pose, sockets de arma), LBS. É o pipeline 3D→2.5D do motor — **não substitui** flipbook de arte à mão (decisão de arte do autor) | `include/umbra/art/SkinnedAnimator.hpp:21-49`; `include/umbra/assets/GltfModel.hpp:60-71` |
| Comando de desenho de sprite | 🟡 `SpriteDrawCmd` tem posição/tamanho/z/flip/alpha/ghost, mas **nenhum retângulo UV/quadro** — desenha o sprite inteiro, sempre | `include/umbra/rhi/Rhi.hpp:36-46` |
| Desenho de sprite no Vulkan | ❌ **Um quad por texel, gerado em CPU a cada frame** (passo 2 se ≥48×48, descarta alpha<0,35), empilhado no mesmo vertex buffer da geometria. Um sprite à mão de 512×512 com ~40% de pixels opacos ≈ 26 mil quads ≈ 157 mil vértices **por personagem, por frame**, antes de inimigos/VFX. O shader texturizado com `uUvRect` existe mas nunca é carregado (§1.0) | `src/rhi/VulkanSwapchain.cpp:2091-2163` (idem `src/rhi/VulkanBackend.cpp:1879+`); `shaders/gbuffer_sprite25d.vert` (`uUvRect`) sem uso |
| Backend software | ✅ `SoftwareRefBackend` rasteriza sprites com bilinear em CPU — útil para CI/headless e referência visual, não para jogo | `src/rhi/SoftwareRefBackend.cpp:636-675,866+` |

**Leitura:** a arte à mão hoje só entraria como sprite estático pequeno desenhado texel a texel. Flipbook exige extensão de motor (§2.1), não só conteúdo.

### 1.2 Texto / UI / menus / diálogos / localização — ❌ bloqueante

| Item | Estado | Evidência |
|---|---|---|
| Fonte/texto | 🟡 Fonte bitmap **5×7 embutida, só maiúsculas ASCII** (minúscula é convertida), dígitos e poucos sinais; qualquer UTF-8 fora em/en-dash vira espaço — **sem acentos pt-BR** ("Ação", "Lúcifer" quebram). Duplicada em dois lugares | `src/rhi/HudRenderer.cpp:221-368`; `src/editor/EditorOverlay.cpp:36-40,299+` |
| HUD | ✅ `HudRenderer` desenha HP, combo, dodge, minimapa de salas, barra de chefe, banner, pausa/vitória/game over — layout fixo em código, sem âncoras/escala configuráveis nem área segura | `include/umbra/rhi/HudRenderer.hpp:10-63`; `src/rhi/HudRenderer.cpp:371-868` |
| Caminho de apresentação da UI | 🟡 Overlay RGBA8 **de tela cheia rasterizado em CPU e enviado inteiro à GPU todo frame** (1920×1080 = ~8,3 MB/frame; em mobile, banda e bateria). Há gancho `custom_rgba8_overlay` reutilizável | `src/rhi/VulkanSwapchain.cpp:2547-2602,2924+`; `shaders/vk_hud.frag` |
| Menus/navegação/foco/botões | ❌ Ausente. Busca por `menu`: **0 arquivos**. `GameFlowState` é só um enum (Title/Playing/Paused/Victory/GameOver) sem telas nem transições implementadas | `include/umbra/game/GameSystems.hpp:17-23` |
| Diálogos | ❌ Ausente. Busca por `dialogue`: **0**. O máximo é `show_banner(const char*)` no scripting e `banner_text` do HUD | `include/umbra/scripting/ScriptHost.hpp:49`; `include/umbra/rhi/HudRenderer.hpp:36-37` |
| Localização | ❌ Ausente. Busca por `localization`/`i18n`: **0**. Strings são literais em código (ex.: "VICTORY", "GAME OVER", "PAUSED") | `src/rhi/HudRenderer.cpp:749-768` |
| UI de editor | 🟡 `EditorOverlay` próprio + gancho opcional Dear ImGui, isolado no editor — não é UI de jogo e não deve vazar para o runtime | `include/umbra/editor/EditorOverlay.hpp:51-54`; `src/editor/EditorOverlay.cpp:963-987` |

### 1.3 Entrada / mobile / Android / Vulkan mobile — ❌ bloqueante

| Item | Estado | Evidência |
|---|---|---|
| Janela desktop | ✅ `IWindow` com `GlfwWindow` (teclado+mouse+gamepad, resize, superfície Vulkan via GLFW) e `HeadlessWindow` determinístico com injeção de input (bom para testes) | `include/umbra/platform/Window.hpp:21-102`; `src/platform/Window.cpp:128-362` |
| Entrada semântica | 🟡 `CharacterInput` é enxuto e acoplado à física (move_x, jump, down, backdash, attack) — sem ações de menu (confirm/cancel), slots, mira direcional, remapeamento ou abstração de dispositivo. Gameplay que ler GLFW direto inviabiliza o port | `include/umbra/physics/Physics2D.hpp:41-49`; `src/platform/Window.cpp:198-251` |
| Toque/multitouch | ❌ Ausente. `Touch`: **0**; `touch` só aparece como "touching" da física | busca textual; `src/physics/Physics2D.cpp:454` |
| Android/iOS | ❌ Ausente por inteiro: `Android`/`ANDROID`/`GameActivity`/`ANativeWindow`/`AAudio`: **0**; nenhum `AndroidManifest.xml`, Gradle, Kotlin/Java, preset ou toolchain mobile | busca textual + listagem da árvore |
| Ciclo de vida mobile | ❌ Sem suspender/retomar, perda/recriação de superfície, orientação, área segura/notch, pausa por foco. O swapchain recria em resize desktop, o que ajuda, mas não cobre o ciclo Android | `src/rhi/VulkanSwapchain.cpp:1170-1443`; `include/umbra/platform/Window.hpp` (sem eventos de ciclo de vida) |
| Vulkan | 🟡 Desktop sólido: 1.3 obrigatório com `dynamicRendering`+`synchronization2`, HDR RGBA16F + D32, 5 passes, present FIFO/Mailbox/Immediate, `preTransform = caps.currentTransform`. **Risco mobile:** aparelhos Android antigos/intermediários frequentemente param em Vulkan 1.0/1.1; exigir 1.3 define um piso alto de aparelho — decisão a medir no spike, não a presumir | `src/rhi/VulkanSwapchain.cpp:248-258,374-380,845,1296,1468,1547-1548`; `src/rhi/VulkanBackend.cpp:145-158,1054` |
| SDL | 🟡 Há detecção de SDL3 GPU e `SdlGpuBackend.cpp` (92 linhas) — verificar no bootstrap se é stub; não é camada de plataforma mobile pronta | `cmake/Backends.cmake`; `src/rhi/SdlGpuBackend.cpp` |
| Áudio mobile / arquivos mobile | ❌ Backends só ALSA/WinMM/Null; save/asset assumem caminho de filesystem desktop, sem diretório de dados do app nem assets empacotados | §1.4, §1.5 |

O documento `repos/symphony/docs/umbra25d/04-lacuna-mobile.md` já mapeava essa lacuna item a item (plataforma, toque, render, áudio, arquivos, térmica, lojas) — o código confirma o diagnóstico. **Divergência de cânone:** aquele documento recomenda adiar o mobile para depois da fatia (opção A) e os prompts dizem "sem Android/iOS"; o cânone atual da retomada manda **spike mobile no Marco 0** e PC+mobile. Vale o cânone atual; os documentos antigos precisam ser marcados como superados nesse ponto, não seguidos.

### 1.4 Áudio — ✅ desktop / ❌ mobile

- ✅ Mixer posicional 2D lock-free (fila SPSC, panning constant-power, atenuação), comandos POD de 32 bytes: `include/umbra/audio/Audio2D.hpp:18-268`.
- ✅ Dispositivo real ALSA (Linux) e WinMM (Windows) + `NullCapture` para headless/CI: `include/umbra/audio/AudioDevice.hpp:52-66`; `src/audio/AudioDevice.cpp:332-354`.
- ✅ WAV PCM (16/24-bit, float, downmix, reamostragem), 5 SFX procedurais, BGM Ogg Vorbis opcional + WAV com crossfade e trilha procedural: `include/umbra/audio/WavLoader.hpp:33-39`; `include/umbra/audio/BgmStreamer.hpp:15-75`.
- ❌ Sem backend mobile (AAudio/OpenSL/Oboe: 0 ocorrências), sem tratamento de interrupção/rota (chamada, fone), sem mixagem pensada para alto-falante de celular. A costura existe (`AudioDevice` por backend); falta o backend.

### 1.5 Save — 🟡 base boa, escopo pequeno

- ✅ `SaveData` versionado, serialização textual, **CRC32**, escrita atômica via temporário+rename, `capture_save`/`apply_save`, checkpoints e portais no `WorldMap`: `include/umbra/game/GameSystems.hpp:52-117`; `src/game/GameSystems.cpp:317-549`.
- 🟡 Escopo é o da campanha demo de 3 salas (máscaras de salas visitadas/limpas em `uint32`, um chefe). Blood Song precisa de progresso de 151 fases, herói, slots/aura, configurações (remapeamento, toque, acessibilidade, idioma) — formato novo ou extensão versionada, decidida antes de gravar save de jogador.
- ❌ Sem noção de diretório de dados por plataforma (desktop/mobile), sem slots de save, sem migração entre versões além do campo `version`.

### 1.6 Hot-reload — ✅ desktop (ferramenta, não runtime mobile)

- ✅ Módulo de jogo dinâmico C-ABI (`UmbraGameModuleAPI`: on_init/on_reload/on_event/on_shutdown) via `dlopen`/`LoadLibraryW` com shadow-copy e arena de estado preservada; módulo de exemplo em `modules/sample_game_module/`; `RoomScriptEngine` com listeners/agendados: `include/umbra/scripting/ScriptHost.hpp:26-140`; `src/scripting/ScriptHost.cpp:39-161`.
- ✅ `TuningHotReloader`: observa `last_write_time` de `.uscene` e recarrega só o `SoTNTuning` ao vivo: `include/umbra/scene/SceneSerializer.hpp:74-102`.
- 🟡 Serviços ao módulo são mínimos (log, sparks, sfx, banner, destravar portal). No mobile, hot-reload/editor/baker ficam no desktop por desenho — nenhum gameplay pode depender deles no aparelho.

### 1.7 ECS e componentes de gameplay — ✅ núcleo / 🟡 uso real raso

| Item | Estado | Evidência |
|---|---|---|
| ECS | ✅ `Registry` sparse-set paginado, IDs geracionais (20b id/12b gen), `emplace/get/has/remove/each` multi-componente, alocador alinhado 64B. Testado | `include/umbra/ecs/Ecs.hpp:57-604`; `tests/test_main.cpp:235-292` |
| Uso do ECS no jogo | 🟡 **Quase decorativo:** `apps/game` e `apps/sandbox` só chamam `registry.create()` para obter IDs; estado vive em structs soltas e `std::vector<EnemyActor>`. Não há componentes de Transform/Velocidade/Sprite/Animação registrados, nem sistemas iterando o registry em gameplay | `apps/game/main.cpp:396-473`; `apps/sandbox/main.cpp:117-120` |
| `Combat2D` | ✅ `CombatComponent`+`Hurtbox2D` (hp, i-frames, hitstun, instâncias de golpe), frame data em ticks 120 Hz, 7 golpes fixos em enum (Light1/2, Heavy, AirSlash, StalkerLunge, WardenSlam, BossLunge), cancelamento por backdash, perfect dodge, eventos de hit. 🟡 Enum fechado e tabela fixa: golpes direcionais, Slots, aura e combo do Blood Song exigem dados dirigidos por tabela, não novos valores de enum a cada golpe | `include/umbra/combat/Combat2D.hpp:15-156` |
| `EnemyAI` | 🟡 FSM limpa (Idle/Patrol/Chase/Telegraph/Attack/Recover/Hitstun/Dead) mas só **2 arquétipos** hardcoded (ShadowStalker, ArmoredWarden) com parâmetros em struct. Os 45 lacaios/16 chefões pedem arquétipo orientado a dados sobre essa FSM, não 45 classes | `include/umbra/gameplay/EnemyAI.hpp:10-57` |
| `Camera25D` | ✅ Follow com look-ahead, limites, trauma shake com RNG determinístico. 🟡 Limites default são de uma sala demo; falta enquadramento por fase/área segura/resolução | `include/umbra/gameplay/Camera25D.hpp:8-51` (arquivo de 51 linhas) |
| Física | ✅ Ponto forte: 120 Hz determinístico, gravidade assimétrica, coyote/buffer, backdash i-frames, one-way, rampas ≤50°, swept AABB, spatial hash. `FixedClock`+interpolação e RNG PCG no core | `include/umbra/physics/Physics2D.hpp:12-242`; `include/umbra/core/EngineLoop.hpp:16-163` |
| Cena/dados | ✅ `.uscene` textual determinístico (plataformas, rampas, pilares, inimigos, luzes, tuning), importador Tiled `.tmj`, JSON de cena. 🟡 `SceneDescriptor` é enxuto (sem triggers de diálogo, ondas, spawns nomeados, parallax de arte) — extensão conforme a fatia pedir, via dados | `include/umbra/scene/SceneSerializer.hpp:16-72`; `include/umbra/scene/TiledLoader.hpp` |
| Memória/jobs/profiler | ✅ FrameArena double-buffered, pool, job system com `parallel_for`, profiler com percentis e Chrome Trace — base boa para mobile, se o render acompanhar | `include/umbra/mem/Allocators.hpp`; `include/umbra/jobs/JobSystem.hpp`; `include/umbra/profiler/Profiler.hpp` |

### 1.8 O que o Symphony já tinha (e o que está superado)

- `docs/umbra25d/00`–`06`: reconciliação, mapa migra/muda/morre, 13 prompts, pipeline CSV→dados, lacuna mobile, checklist de aceite, reconciliação de fichas. O diagnóstico de lacunas (flipbook, texto/UI, mobile) **se confirma no código** — este inventário é a evidência que faltava.
- `prompts/00`–`12`: bootstrap/inventário → camada de jogo → dados CSV → herói → combate/slots → HUD → inimigos → fase/save → fases 1–9 → Guardião → áudio → menus → polimento. A ordem lógica serve, mas **pressupõe** flipbook/texto/mobile resolvidos ou adiados e usa nomes antigos (Libras etc. — o próprio `prompts/README.md` avisa). Precisa de prompts novos de extensão inseridos antes dos dependentes (§5) e de atualização de cânone (heróis reais, 45 lacaios, mobile no Marco 0).

---

## 2. (b) Menor extensão proposta para cada lacuna bloqueante

Princípio: extensão mínima que destrava a fatia sem reescrever o motor, atrás das costuras existentes (`art`, `rhi`, `platform`, `audio`), com teste em `ctest` para cada peça e sem quebrar os checks existentes. Nada de framework genérico.

### 2.1 Flipbook 2D texturizado (bloqueante nº 1)

Sem isto não há arte à mão animada; e sem desenho texturizado, nem sprite estático grande é viável.

1. **Dados de clip (arquivo, não código):** atlas PNG (albedo; normal/DRMO/emissive opcionais, reaproveitando `PngCodec`) + sidecar JSON/texto com grade ou retângulos por quadro, pivô, duração por quadro (ou fps), loop/ping-pong/once, eventos nomeados por quadro (ex.: `hit_on`, `footstep`, `socket:weapon x,y`). Formato versionado e validável por ferramenta; atlas ≤2048×2048 (orçamento mobile já registrado no Symphony).
2. **Tipos mínimos no motor** (`include/umbra/art/Flipbook.hpp` ou equivalente): `FlipbookClip` (quadros com UV rect + duração + eventos), `FlipbookPlayer` determinístico em ticks de 120 Hz (play/pause/velocidade, quadro atual, eventos disparados no tick) — componente ECS registrável, sem alocação no tick.
3. **Desenho texturizado de verdade:** adicionar `uv_rect` (offset+escala) ao `SpriteDrawCmd` (`include/umbra/rhi/Rhi.hpp:36-46`) e um caminho de quad texturizado único por sprite nos backends Vulkan (ativando/adaptando o `gbuffer_sprite25d` que já tem `uUvRect`, com cache de textura por atlas) e software (amostrar sub-retângulo). O caminho atual texel-a-texel fica só para sprites procedurais pequenos/legado, com teto explícito de vértices e aviso.
4. **Aceite:** clip de teste (ex.: 8 quadros) tocando em loop e once com eventos nos ticks certos (teste unitário determinístico); mesmo clip renderizado headless (software) e no swapchain; contagem de vértices por sprite = 6, independente do tamanho da arte; `ctest` verde sem regressão.

Fora do escopo mínimo: blend entre clips, IK 2D, editor de animação. Crossfade, se necessário, é troca de alpha entre dois quads — depois.

### 2.2 Texto / UI / menus / diálogos / localização (bloqueante nº 2)

1. **Fonte real via atlas:** gerar offline (ferramenta de build, não runtime) um atlas de glifos PNG + métricas (avanço, bearing, kerning básico) a partir de uma fonte gótica licenciada para o jogo, cobrindo pt-BR completo (acentos, cedilha) e pontuação. Runtime só decodifica UTF-8 → codepoint → quad; sem dependência de FreeType no aparelho. A fonte 5×7 fica para debug/editor.
2. **Texto mínimo:** medir, quebrar linha por largura, alinhar (esq/centro/dir), escala por resolução com tamanho mínimo legível, cor/alpha/sombra. Desenho como quads texturizados no passe de overlay — e, para não pagar upload de tela cheia por frame no mobile, overlay em resolução lógica fixa (ex.: 1920×1080) com upload só quando sujo, ou quads de UI direto na GPU; a decisão sai do spike (§4), o requisito é não rasterizar+enviar tela cheia em CPU a 60 fps no aparelho.
3. **UI immediate-mode enxuta da camada de jogo** (não framework do motor): painel, rótulo, botão/lista com foco navegável por teclado/gamepad/toque, âncoras em cantos seguros + margem, escala a partir de 1920×1080, teste em 16:9, ~19,5:9 e retrato (aviso de paisagem). Menus da fatia (principal, pausa, mapa, seleção) e caixa de diálogo (nome, texto com quebra, avançar, retrato opcional) são telas sobre isso.
4. **Localização por chave desde o dia 1:** tabela de strings (CSV fonte → arquivo gerado) `chave → pt-BR` (e espaço para outros idiomas), código só referencia chave; validador acusa chave faltante/órfã e texto embutido em imagem é proibido. Diálogos são dados (sequência de falas por chave), não strings em código.
5. **Aceite:** tela de menu + diálogo de teste com acentos renderizados headless e no desktop; navegação completa sem mouse; troca de idioma de teste (pt-BR → pseudo-locale) sem recompilar gameplay; `ctest` cobrindo UTF-8, quebra de linha e tabela de strings.

### 2.3 Mobile (bloqueante nº 3) — menor extensão é o spike virar plataforma

Detalhado como plano em §4. A extensão mínima permanente que o spike deve deixar:

1. **Costura de plataforma:** estender `umbra::platform` com eventos de ciclo de vida (suspender/retomar/perda de superfície/foco), área segura, orientação e diretórios (dados do app, cache) — implementados no desktop (alt-tab exercita o mesmo caminho) e no Android.
2. **Entrada semântica única:** ações (mover, pular, atacar, esquivar/backdash, slots 1–4, pausa, confirmar/cancelar, direção) produzidas por teclado, gamepad e **toque multitouch** (botões virtuais configuráveis em dados: posição/tamanho/opacidade/espelhado, área de toque > desenho). Gameplay nunca lê tecla/dedo/GLFW.
3. **Backend Android:** janela/superfície Vulkan via NDK (GameActivity ou NativeActivity — decidir no spike), áudio via AAudio atrás de `AudioDevice`, assets empacotados + save no diretório do app, build reproduzível (preset/toolchain) gerando APK instalável; runtime sem editor e sem hot-reload.
4. **Níveis de qualidade:** o que reduz primeiro (resolução interna, Bloom/passes, partículas, overlay) definidos e medidos em aparelho — não extrapolados do desktop.
5. **Aceite:** os critérios do spike (§4.3) viram testes/roteiro repetível; desktop continua verde no `ctest`.

iOS não entra na menor extensão: sem Vulkan nativo, é um segundo backend (Metal ou MoltenVK). O cânone PC+mobile é atendido primeiro com Android; iOS é decisão posterior informada pelo custo real — registrar isso explicitamente para não prometer o que não foi provado.

---

## 3. Riscos que o inventário expõe (além das três lacunas)

- **Piso Vulkan 1.3** pode excluir grande parte dos aparelhos Android; baixar para 1.1/1.0 (renderpass clássico, sem Dynamic Rendering/Sync2) é trabalho de RHI, não flag. O spike mede; a decisão de piso é do autor com dados na mão.
- **Custo de frame da UI e dos sprites em CPU** (overlay tela cheia + quads por texel) é o gargalo provável em mobile, não a simulação 120 Hz. As extensões 2.1/2.2 atacam exatamente isso.
- **`umbra_descent` como atalho:** reaproveitar campanha/combate dele sem auditoria importa nomes, valores e estrutura fora do cânone. Tratar como referência descartável até prova contrária.
- **ECS subutilizado:** se a camada de jogo nascer em vetores soltos como `apps/game`, perde-se o motivo do motor próprio. A fatia deve registrar componentes de verdade (transform, física, combate, IA, flipbook, sprite) e iterar pelo registry.
- **Divergência de versão/commit** (1.1.1 × 1.1.0, sem tag): bootstrap precisa fixar o commit-base e registrar a divergência, não "corrigir" em silêncio.

---

## 4. (c) Plano do spike mobile Android (Marco 0, issue 7)

**Objetivo:** provar ou refutar, em aparelho real e com prazo fechado, que o Umbra25D roda um recorte mínimo do Blood Song no Android — antes de investir na fatia. Spike é experimento descartável com relatório; o que sobrevive são as costuras (§2.3) e os números.

### 4.1 Escopo

**Dentro:** build Android instalável (APK debug assinado localmente) a partir do mesmo código C++; paisagem forçada; superfície Vulkan e swapchain no aparelho; um cenário de teste com fundo, plataformas e **um personagem flipbook texturizado** (§2.1 mínimo ou protótipo equivalente) se movendo com física 120 Hz; HUD mínimo com texto acentuado; botões de toque multitouch (mover + pular + atacar simultâneos); um SFX e um loop de BGM; suspender/retomar (home, ligação simulada, troca de app) sem crash e com pausa; save gravado e relido após fechar/reabrir; medição de frame time, resolução real, temperatura/bateria em sessão de 10 min.
**Fora:** loja/publicação, iOS, gamepad Bluetooth, arte final, fases 1–10, otimização fina, hot-reload/editor no aparelho.

### 4.2 Passos

1. **Pré-condições registradas:** aparelho de referência nomeado (modelo, Android, GPU, versão de Vulkan reportada) + um segundo aparelho mais fraco se houver; piso mínimo candidato declarado antes de começar. Sem aparelho real, spike não começa (emulador não valida GPU/térmica/toque).
2. **Build mínimo:** toolchain NDK + preset CMake Android; compilar `umbra_engine` sem editor, sem GLFW/ALSA/WinMM; resolver o que quebra (filesystem, threads, `dlopen`, shaders SPIR-V embarcados) registrando cada atrito.
3. **Plataforma:** Activity + janela/superfície, ciclo de vida completo (criar/destruir superfície, foco, orientação, área segura), diretórios de dados/assets.
4. **Render:** instanciar o caminho Vulkan existente no aparelho; se o aparelho não tiver Vulkan 1.3 + Dynamic Rendering + Sync2, registrar o fato e o custo estimado das alternativas (piso alto × caminho 1.1/1.0 × GLES) — **não** improvisar um segundo RHI dentro do spike sem decisão.
5. **Entrada e áudio:** multitouch com rastreio por dedo alimentando as ações semânticas; AAudio com SFX+BGM e comportamento em interrupção.
6. **Medição:** frame time P50/P95/P99, draws/vértices, memória, 10 min contínuos (térmica/bateria), tempos de abertura e de retorno do suspend; vídeo curto do recorte jogável.
7. **Relatório de decisão:** o que funcionou, o que quebrou, números, piso de aparelho recomendado, custo estimado do port completo e recomendação (seguir / ajustar piso / repensar render). Desktop: `ctest` verde ao final — spike não pode regredir o PC.

### 4.3 Critérios de sucesso / fracasso (escritos antes)

**Sucesso (todos):** APK instala e abre em paisagem no aparelho de referência; recorte jogável a **60 fps sustentados por 10 min** (P95 de frame ≤16,7 ms) na resolução declarada do nível de qualidade testado; toque simultâneo de 3 pontos sem perder ação; flipbook texturizado animando com custo de vértices constante; texto pt-BR legível; áudio sem cortes em uso normal; suspender/retomar 10× sem crash, tela preta ou perda de save; save persiste após fechar o app; relatório com números entregue.
**Fracasso (qualquer um):** aparelho de referência não suporta o caminho Vulkan exigido e não há piso aceitável; frame time ou térmica inviabilizam 60 fps no recorte mínimo mesmo no nível baixo de qualidade; ciclo de vida instável (crash/perda de superfície sem recuperação); build não reproduzível por outra pessoa a partir do relatório. Fracasso do spike não mata o projeto — mata a **hipótese** e força decisão do autor (piso de aparelho, caminho de render alternativo ou ordem PC→mobile) antes da fatia, que é exatamente para isso que ele existe no Marco 0.

---

## 5. (d) Sequência bootstrap → fatia vertical

Cada etapa tem portão: não avança com `ctest` regredindo nem com critério do portão aberto. Os prompts 00–12 do Symphony são reaproveitados como base, com inserções e correções de cânone marcadas.

**Marco 0 — Fundação (antes de qualquer gameplay)**
0.1 **Bootstrap/inventário** (prompt 00, atualizado): fixar commit-base e divergência 1.1.1×1.1.0; build `release` limpo; `ctest --preset release` com total real de checks registrado (esperado ~7.625, divergência explicada); smoke headless dos executáveis; inventário de APIs com arquivo:linha (este documento é a primeira versão; o bootstrap confirma no build). *Portão: base factual assinada.*
0.2 **Entrada semântica + camada de jogo** (prompt 01): onde o Blood Song vive na árvore (recomendação: pasta de jogo ligada a `umbra_engine`, como `games/` já sugere, sem contaminar o motor); ações semânticas; cena de teste vazia rodando desktop/headless. *Portão: gameplay não lê GLFW.*
0.3 **Extensão flipbook texturizado** (§2.1) com clip de teste. *Portão: aceite 2.1.4.*
0.4 **Extensão texto/UI/localização** (§2.2) com menu+diálogo de teste acentuados. *Portão: aceite 2.2.5.*
0.5 **Spike mobile Android** (§4) em paralelo a 0.3/0.4 assim que houver recorte mínimo. *Portão: critérios 4.3 julgados e decisão de piso registrada.* Se o spike falhar, a fatia não começa até o autor decidir o caminho — é o sentido de ele estar no Marco 0.

**Marco 1 — Núcleo jogável (fatia, parte 1)**
1.1 Dados canônicos CSV→runtime (prompt 02) com validador; nenhum número hardcoded.
1.2 Alaric jogável: movimento/estados sobre a física, flipbook real (placeholder de arte no formato final), câmera por área (prompt 03, nome corrigido).
1.3 Combate direcional + combo + Slots sobre `Combat2D` orientado a dados (prompt 04).
1.4 HUD da fatia sobre texto/UI novos: vida/aura/slots/combo/barra de chefe, âncoras seguras (prompt 05 reescrito sobre §2.2).

**Marco 2 — Fatia vertical fases 1–10 (parte 2)**
2.1 Lacaios do Estágio 1 sobre `EnemyAI` orientado a dados (prompt 06, elenco conforme fichas: 9 do estágio, estreia conforme reconciliação).
2.2 Fase base, ondas, checkpoints, save de progresso versionado (prompt 07).
2.3 Fases 1–9 em `.uscene`/`.tmj` (prompt 08) com diálogos por chave.
2.4 Guardião da Floresta, fase 10 (prompt 09).
2.5 Áudio da fatia (prompt 10) desktop + caminho mobile provado no spike.
2.6 Menus e fluxo completo (prompt 11) sobre §2.2: principal → mapa → fase → pausa → vitória/derrota → mapa, sem mouse obrigatório, toque no Android.
2.7 Polimento, desempenho e builds (prompt 12 estendido): Linux/Windows **e APK Android** do recorte da fatia; orçamentos de atlas/partículas/passes; checklist de aceite do Symphony (`05`) atualizado para o cânone atual.

**Regras transversais:** `ctest` sem regressão bloqueante em toda entrega (total de checks só sobe); toda API nova nasce com teste; arte placeholder já no formato final (atlas+sidecar, fonte atlas, strings por chave) para não refazer pipeline; retorno do Antigravity conferido contra cânone e contra este inventário antes de escalar para as 151 fases.

---

## 6. Decisões que só o autor pode tomar (perguntas abertas)

1. **Aparelho de referência Android** disponível para o spike (modelo/SO) e piso mínimo aceitável se Vulkan 1.3 excluir aparelhos fracos.
2. **iOS:** confirmar Android primeiro (iOS como decisão posterior) ou exigir os dois no lançamento — muda custo e ordem.
3. **Destino do `umbra_descent`:** referência descartável, base a auditar ou remoção do build padrão.
4. **Fonte gótica** para UI/diálogos (licença de uso no jogo) — sem ela, §2.2 usa placeholder licenciado e troca depois pelo mesmo pipeline.
5. **Onde a camada de jogo vive** na árvore do Umbra25D (proposta em 0.2) e quem opera o Antigravity com acesso ao repo.

## Fontes consultadas

- `repos/umbra`: README, CHANGELOG, `CMakeLists.txt`, `CMakePresets.json`, `cmake/Backends.cmake`, `cmake/Shaders.cmake`, headers em `include/umbra/**`, implementações citadas em `src/**`, `apps/game/main.cpp`, `modules/sample_game_module/`, `games/umbra_descent/`, `shaders/`, `tests/test_main.cpp`, `.github/workflows/ci.yml`.
- `repos/symphony/docs/umbra25d/00`–`06` (sobretudo `04-lacuna-mobile.md`) e `repos/symphony/prompts/00`–`12` + README — usados como diagnóstico/plano prévio, com as divergências de cânone marcadas no texto.
