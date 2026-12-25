# Validação do Prompt 3 — texto/UI/menus/localização pt-BR (Marco 0)

**Data:** 2026-12-25 · **Entrega:** PR #15 do `Blvckbirdie/umbra25d`,
branch `feat/marco0-p3-text-ui-loc` @ `17e4629`, base `main` @ `ee3a49c`
(Prompt 2 mergeado). **Especificação:** `docs/umbra25d/especificacoes-motor/02-texto-ui-localizacao.md`.

## Veredito separado: técnica × visual

- **TÉCNICA: APROVADA.** PR #15 mergeada no umbra25d
  (merge `1745235`). Piso bloqueante do `ctest` atualizado:
  **10.097 → 10.987 checks, 0 falhas** (8.858 `umbra_tests` +
  2.129 `umbra_descent_tests`; +890 novos).
- **VISUAL: REPROVADO pelo autor.** Nas palavras dele (2026-12-25):
  *"o menu está com um design muito quadrado, não tem textura, não
  tem definição, não tem contraste, não está da forma que eu quero.
  Ele precisa seguir essa amostra de traços em tudo: não só nos
  bonecos, não só no design dos personagens, mas também dos menus,
  das telas de configuração, das telas de edição de habilidade, da
  loja. Todo tipo de design que envolve o jogo precisa passar por
  esse critério, ele tem que ser aprovado nesse critério."*
  O atlas de UI entregue (`assets/ui/ui_atlas.png`, 256×128) é
  **placeholder técnico, não arte aprovada** — como o próprio
  relatório do Antigravity registrava (arte final das molduras fora
  de escopo; contraste baixo nos botões). A correção é o
  **Prompt 3.1** (passe de arte de UI), no pacote de prompts, com
  aprovação visual do autor por captura antes/depois.

## Conferência diff × relato

Diff real conferido arquivo a arquivo: **26 arquivos, +8.075/−55**,
exatamente como relatado. Novos: `SemanticInput`, `Localization`,
`BitmapFont`, `UiSystem` (headers + implementação), ferramentas
offline `generate_font_atlas.py`/`generate_localization.py`, atlas
de fonte Grenze Gotisch 700 (512×512) e Alegreya Sans 700 (512×256)
com licenças OFL-1.1, `strings.csv` (53 chaves) + gerados +
pseudo-locale, atlas de UI placeholder. Editados: `CMakeLists.txt`
(4 fontes), Save v2 em `GameSystems`, `HudRenderer` (strings
migradas, 5×7 marcada debug/legado), ordenação `z_layer` antes de
`atlas_id` no `VulkanSwapchain`, +384 linhas de teste. Nenhum
gameplay, nenhum número de combate, `gbuffer_sprite25d` intocado,
versão CMake 1.1.1 mantida.

CI: no relato, run `#51830209305` com os 5 jobs pendentes; o
connector não expõe check-runs de Actions (status combinado
`pending`, 0 statuses), então o CI não foi confirmado
independentemente deste lado — mesmo limite registrado no Prompt 2.
A matriz local relatada (GCC `-Werror`, ctest 10.987/10.987, smokes
headless Vulkan) e a conferência do diff sustentam o aceite técnico
sem fingir confirmação de CI.

## Aceite item a item (especificação 02, §4)

1. **Acentos pt-BR** — PASS. "Ação", "Lúcifer", "poção", "Guardião
   da Floresta" presentes em `strings.csv`/gerados e cobertos em
   `test_text_ui_localization_p3()`; capturas Vulkan headless do
   menu/diálogo em pt-BR relatadas (181 quads, 3 binds, 0 vértices
   legados).
2. **Navegação sem mouse + toque simulado** — PASS (relato + testes
   de foco/`SemanticInput`/`VirtualTouchPad` no diff).
3. **Pseudo-locale sem recompilar** — PASS. `qps-PLOC` gerado
   (~40% de expansão), captura sem tofu nem quebra de layout.
4. **Validador + sem string literal nova de UI** — PASS. Validador
   reprova com `ERR_MISSING_KEY` nomeado; no diff, UI referencia
   chaves (`hud.combo_fmt`, `hud.boss_phase_fmt` etc.); literais
   restantes são mensagens de erro internas e os formatos migrados.
5. **HUD 16:9 e ~19,5:9 + custo** — PASS técnico. Capturas nos dois
   formatos com âncoras seguras, barra do chefão 65%/35%, combo,
   Slots 1–4, poções. Custo de UI a 1920×1080: **8,341 → 0,0223 ms
   P50** (9,236 → 0,0275 ms P95), upload tela cheia **8.294.400 B →
   0 B/frame**, 278 quads/1.668 vértices, 3 binds. O overlay CPU
   que consumia ~60% do frame deixou de existir no caminho do jogo.
   (Frame total em Lavapipe continua sem GPU real — revalidação em
   hardware segue obrigatória, como no Prompt 2.)
6. **Toque ≥ 64 px configurável e persistido; poção própria** —
   PASS. `VirtualTouchPad` com hitbox > desenho, espelhamento para
   canhotos, ação `Potion` própria; persistência no **Save v2**
   (`locale`, `touch_scale`, `touch_opacity`, `touch_mirrored`,
   `blood_accessibility`) com migração automática v1 → v2 sob
   CRC32, testada.
7. **Fonte 5×7 restrita a debug/editor** — PASS. Marcada
   `DEBUG/LEGACY ONLY` no `HudRenderer`; nenhuma tela do jogo a usa.

## Critério visual registrado como cânone (2026-12-25)

A observação do autor virou regra permanente, registrada na ficha
técnica estética §7.1, nos pilares de design (Pilar 3) e no pacote
de prompts: **toda superfície visual do jogo** — menus, HUD,
configuração, edição de habilidade/slots, loja, diálogos, morte,
vitória, botões de toque — segue a mesma amostra de traços dos
personagens (gótico à mão, Demon Slayer/dark cartoon, 2XKO/Arcane),
com moldura desenhada à mão, textura pictórica visível, definição
de contorno e contraste texto/fundo ≥ 4,5:1; nada de painel
quadrado chapado sem textura. Placeholder técnico nunca é arte
aprovada; aprovação visual é do autor, por captura.

## Próximo passo

Prompt 3.1 (passe de arte de UI) pronto para colar, no pacote de
prompts (`docs/antigravity/pacote-prompts-antigravity.md`), antes do
Prompt 4 (spike mobile) ou em paralelo a ele — a base técnica não
depende do passe visual, mas nenhuma tela é dada como final sem o
veredito do autor.
