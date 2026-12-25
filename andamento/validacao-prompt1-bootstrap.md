# Validação do Prompt 1 — bootstrap do Umbra25D (2026-12-24)

Retorno do Antigravity conferido item a item contra o código dos
repositórios. Veredito geral: **relatório aprovado** — as 9
divergências se confirmam no código; nenhuma foi corrigida em
silêncio, como mandava o prompt. O Prompt 2 segue com as correções
incorporadas.

## Veredito por divergência

1. **Versão CMake 1.1.1 × cânone/changelog 1.1.0 — CONFIRMADA.**
   `CMakeLists.txt` declara `VERSION 1.1.1`; `CHANGELOG.md` para em
   `[1.1.0] - 2026-12-23`. Decisão: registrar como está; o cânone
   passa a citar o motor como Umbra25D (base 1.1.0, CMake 1.1.1) e a
   reconciliação de versão é tarefa do dono do motor, não bloqueia o
   Marco 0.
2. **ctest 9.848 checks × 7.625 documentados — CONFIRMADA no relato,
   piso novo travado.** O README ainda diz 7.625 em três lugares; o
   total real relatado é 9.848 (7.719 + 2.129, 0 falhas).
   **Piso bloqueante de todos os prompts seguintes: ≥ 9.848 checks,
   0 falhas; só pode subir.** Pacote e especificações atualizados.
3. **Shader `gbuffer_sprite25d` não é drop-in — CONFIRMADA.**
   O fragment declara 3 saídas MRT deferred; o pipeline Vulkan ativo
   é Forward+ HDR single-attachment (`R16G16B16A16_SFLOAT` +
   D32). Decisão: Prompt 2 escreve shader de flipbook novo no estilo
   `vk_*`, reaproveitando só o conceito de `uUvRect`; nada de ativar
   passe deferred para sprite 2D.
4. **`load_multilayer_sprite_png` expande atlas — CONFIRMADA.**
   `MultiLayerSprite25D` guarda Vec4+Vec3+Vec4+Vec3 = 56 B/px;
   2048×2048 → ~234,9 MB em RAM, contra 16 MB do RGBA8 direto
   (PngCodec aceita até 8192×8192/32M px). Decisão: atlas carrega
   como textura RGBA8 direto, nunca por essa função; limite prático
   ≤2048×2048 e ≤4 atlas residentes na fatia (≤64 MB).
5. **GLFW direto no editor — CONFIRMADA.** `apps/editor/main.cpp`
   inclui e chama GLFW fora de `Window.cpp`. É ferramenta desktop,
   fora dos builds mobile; entra no spike como item de exclusão
   garantida, sem bloquear o flipbook.
6. **Hot-reload sem flag — CONFIRMADA.** Sem
   `UMBRA_ENABLE_HOT_RELOAD`; `ScriptHost.cpp` usa `dlopen` direto.
   Decisão: criar a flag `OFF` para Android/iOS entra no spike
   mobile (Prompt 4), junto de editor/baker/GLFW/ALSA/WinMM fora.
7. **SPIR-V solto — CONFIRMADA.** `.spv` lidos via `std::ifstream`
   e `UMBRA_SHADER_SPV_DIR`. Decisão: embarcar no binário/pacote do
   app entra no spike mobile; desktop pode manter o caminho atual.
8. **iOS/Metal ausente — CONFIRMADA.** Zero Metal/MoltenVK no
   código (ocorrências de "metallic" são material, não backend).
   Proposta para aprovação do autor: **MoltenVK primeiro**,
   reaproveitando pipeline Vulkan e SPIR-V; Metal nativo só se o
   spike provar limite concreto. Aparelhos de referência já
   calculados em
   `docs/decisoes-2026-12-24/pendencias-resolvidas/01-aparelhos-referencia.md`
   (Android piso Galaxy A34 5G, referência A54/Pixel 7a; iPhone piso
   12, referência 13; PC mínimo GTX 1050 Ti/RX 560).
9. **Deslocamentos de linha — CONFIRMADA, sem consequência.**
   Arquivos cresceram pós-v1.1.1; referências arquivo:linha das
   especificações são guia, o código atual manda.

## O que mudou nos prompts

- Piso do `ctest` 7.625 → **9.848** em todo o pacote e nas
  especificações do Marco 0.
- Prompt 2: shader novo estilo `vk_*` no Forward+ ativo (sem
  reaproveitar o deferred), atlas RGBA8 direto com limite de
  memória, grau de sangue já decidido (escala S0–S4).
- Spike mobile (Prompt 4) ganha adendo: flag de hot-reload, SPIR-V
  embarcado, decisão de backend iOS e aparelhos de referência.
