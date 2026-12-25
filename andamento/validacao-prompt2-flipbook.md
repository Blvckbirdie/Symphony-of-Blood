# Validação do Prompt 2 — flipbook 2D (Marco 0)

**Data:** 2026-12-24 · **PR:** Blvckbirdie/umbra25d#14 (`feat/marco0-p2-flipbook-2d`, commit `888e57a`, base `044e40db`) · **Merge:** `ee3a49c` · **Veredito: APROVADO com aceite estrutural; critério de frame time em GPU desktop pendente de hardware (ver §3).**

## 1. Conferência diff × relato

14 arquivos, +5.578/−40, exatamente como relatado. `shaders/gbuffer_sprite25d.*` intocado; nenhum gameplay; nenhum arquivo de cânone. Novos: `Flipbook.hpp/cpp`, `FlipbookConverter.hpp/cpp`, `apps/flipbook_tool/main.cpp`, `shaders/vk_sprite25d.vert/frag`. Editados: `Rhi.hpp` (campos ao final de `SpriteDrawCmd`), os três backends, `CMakeLists.txt`, `ci.yml`, `tests/test_main.cpp` (+768 linhas, +249 checks).

CI: relato de 4/5 jobs PASS (GCC, Clang, ASan/UBSan, Windows MSVC) com cppcheck pendente no momento do relato; cppcheck local do Antigravity passou (0 achados reais). O connector GitHub não expõe check-runs de Actions para confirmação independente do job cppcheck — registrado como não confirmado deste lado, sem bloquear: matriz local completa (GCC/Clang/ASan-UBSan/sem-editor) e os 4 jobs principais passaram.

## 2. Aceite item a item (especificação 01, §4)

1. **Clip 12 quadros loop/once/ping_pong, eventos nos ticks exatos — PASS.** Teste determinístico com durações irregulares (soma 46 ticks), `hit_on` no tick 10, `hit_off` 23, `footstep` 34, `finished` 46; loop com wrap e reemissão; ping-pong sem duplicar extremos; pause/resume, `set_speed` 0,5/0 (hitstop sem reemitir)/NaN sanitizado; determinismo bit a bit entre instâncias.
2. **Render headless + Vulkan, pivô no chão, flip espelhando — PASS.** Software e Vulkan nos testes; pivô {0,5; 1,0} com sprite acima de y=0; faixa assimétrica espelha com `flip_x`; sockets espelham em torno do pivô.
3. **6 vértices/sprite por contador — PASS.** 256×256 e 1024×1024 = 6 vértices; 15 sprites (herói + 12 lacaios + 2 ghosts) = 90 vértices, 1 bind de atlas.
4. **Conversor aceita/reprova com erro nomeado — PASS.** Folha 4×3 → atlas+sidecar; GIF89a sintético com delay convertido a ticks; reprova `ERR_MISSING_CONTROL`, `ERR_UNLOCKED_PROPORTION`, `ERR_FRAME_OUT_OF_ATLAS`, `ERR_INVALID_DURATION`, `ERR_UNNAMED_ENTRY`, `ERR_ATLAS_TOO_LARGE`. Decodificador GIF isolado na biblioteca offline, nunca linkado ao runtime.
5. **Dano localizado normal/espelhado — PASS.** 4 regiões nos dois flips, ponto de impacto mundo→canvas respeitando pivô/flip, evento com região/força/ângulo/ponto, escala S0–S4 e acessibilidade Full/Reduced/Off.
6. **Cena de referência 60 fps, P95 ≤16,7 ms desktop — PENDENTE DE HARDWARE** (ver §3). Estrutura comprovada: 13 sprites = 78 vértices, 1 bind, 5 draw calls, ECS ~4–5 µs/frame; tempo medido só em Lavapipe CPU.
7. **Legado com teto e aviso, sem regressão — PASS.** Teto 12.000 vértices/sprite e 60.000/frame com contador e aviso; smokes headless rc=0; ctest 9.848 → **10.097 checks, 0 falhas**.

## 3. Decisão sobre o P95 pendente

O critério **não foi medido** em GPU desktop (VM CPU-only, Lavapipe + readback síncrono) e não fingimos que foi. Decisão: **aceite estrutural agora** — o custo de geometria foi eliminado (78 vértices, 1 bind, 5 draw calls; o tempo em Lavapipe escala por área de pixels, ou seja, é fill-rate de CPU, não do desenho) — com **revalidação obrigatória** do P95 ≤16,7 ms em três pontos, sem travar o Marco 0:

1. no spike mobile (Prompt 4), nos aparelhos de referência Android/iOS;
2. no PC do autor, na primeira build jogável (Alaric, Prompt 5);
3. como item do portão da fatia vertical 1–10 — sem P95 medido em hardware real, a fatia não fecha.

Se a revalidação reprovar, o gargalo esperado é fill-rate/overdraw (orçamento §3.4), não vértices; a mitigação registrada é compressão de textura (ASTC/BC) decidida por medição no spike.

## 4. Novo piso bloqueante

`umbra_tests` ≥ 7.968 e total `ctest --preset release` ≥ **10.097 checks, 0 falhas**, enquanto `umbra_descent_tests` (2.129) estiver no build padrão. Pacote de prompts atualizado.
