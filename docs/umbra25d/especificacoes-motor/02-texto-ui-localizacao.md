# Pacote 02 — Texto / UI / menus / localização pt-BR no Umbra25D (Marco 0, issue nº 3)

**Objetivo:** menu, HUD, diálogos e strings localizáveis com **acentos pt-BR** ("Ação", "Lúcifer", "poção" renderizam), navegáveis por teclado/gamepad/toque, sem rasterizar tela cheia em CPU a cada frame. Lacuna bloqueante nº 2: hoje só existe fonte bitmap 5×7 maiúscula ASCII sem acentos, duplicada no HUD e no editor; `menu`/`dialogue`/`localization` = 0 ocorrências.

**Cânone de UI que o sistema precisa servir:** interface desenhada à mão (molduras de ferro retorcido, pergaminho escuro, ícones pintados; nada de retângulos limpos de aplicativo); cor de destaque = aura do herói selecionado; fonte gótica legível p/ títulos + fonte simples de alta leitura p/ números/textos longos, contorno escuro sobre o jogo, texto mínimo 20 px em 1080p; HUD (retrato, vida vermelho-sangue, barra de aura, combo à direita com marcos 10/25/50/100, Slots 1–4 com véu de recarga, barra do chefão inferior central com nome e marcas de fase — Guardião 65%/35% —, indicador de poções); telas (seleção de herói, mapa de fases, preparação de slots, menus principal/pausa/opções/morte/vitória); base 1920×1080 responsiva, áreas seguras com margem ≥48 px, paisagem obrigatória no mobile; **botões de toque ≥64×64 px em 1080p** com área de toque maior que o desenho, configuráveis (tamanho/opacidade/espelhado p/ canhotos), só aparecem com toque; ação de **poção própria** (botão/tecla dedicados, não menu).

---

## 1. Bootstrap / inventário de APIs reais (antes de codar qualquer linha)

Confirmar no código atual do `Blvckbirdie/umbra25d` e registrar (arquivo:linha):

1. Commit-base, divergência 1.1.1 × 1.1.0, build `release` limpo e total real do `ctest` (piso ≥7.625 checks) — mesmo bootstrap do pacote 01; reaproveitar se já feito, sem repetir build à toa.
2. Fonte 5×7: onde vive e como mapeia (`src/rhi/HudRenderer.cpp:221-368`; duplicada em `src/editor/EditorOverlay.cpp:36-40,299+`); confirmar que minúscula é convertida, UTF-8 fora de en/em-dash vira espaço e acento quebra. Ela fica só para debug/editor — não apagar sem substituto no HUD.
3. `HudRenderer` (`include/umbra/rhi/HudRenderer.hpp:10-63`; `src/rhi/HudRenderer.cpp:371-868`): o que já desenha (HP, combo, dodge, minimapa, barra de chefe, banner, pausa/vitória/game over), layout fixo em código, strings literais ("VICTORY", "GAME OVER", "PAUSED" em `HudRenderer.cpp:749-768`).
4. Caminho de apresentação: overlay RGBA8 tela cheia rasterizado em CPU e enviado inteiro à GPU todo frame (`src/rhi/VulkanSwapchain.cpp:2547-2602,2924+`; `shaders/vk_hud.frag`), gancho `custom_rgba8_overlay`, custo ~8,3 MB/frame em 1080p. Medir o custo real de frame desse upload no desktop.
5. Entrada semântica atual: `CharacterInput` enxuto e acoplado à física (`include/umbra/physics/Physics2D.hpp:41-49`; `src/platform/Window.cpp:198-251`) — confirmar ausência de ações de menu (confirmar/cancelar), slots, poção, pausa e remapeamento; gameplay/UI não podem ler GLFW direto (senão o port mobile morre).
6. `GameFlowState` (`include/umbra/game/GameSystems.hpp:17-23`): enum Title/Playing/Paused/Victory/GameOver sem telas/transições — é a costura de fluxo a estender, não a reescrever.
7. Scripting/banner: `show_banner(const char*)` (`include/umbra/scripting/ScriptHost.hpp:49`) e `banner_text` do HUD — único "diálogo" atual.
8. Quad texturizado do pacote 01 (`uv_rect` no `SpriteDrawCmd`): texto e UI desenham pelo mesmo caminho; se o pacote 01 ainda não pousou, esta extensão define o quad mínimo compartilhado e o 01 reaproveita — nunca dois caminhos de quad.
9. Save/configuração: `SaveData` versionado com CRC32 (`include/umbra/game/GameSystems.hpp:52-117`) — onde persistem idioma, remapeamento, tamanho/opacidade de botões de toque e acessibilidade (extensão versionada, decidida antes de gravar save de jogador).
10. Pipeline CSV existente do Symphony (CSV fonte → arquivo gerado, validador): a tabela de strings nasce nesse padrão, não em formato novo inventado.

**Portão do bootstrap:** relatório dos 10 itens + custo medido do overlay. Sem isso, não codar.

## 2. Menor extensão possível

Cinco peças, nada além:

1. **Fonte-atlas offline:** ferramenta de build gera atlas de glifos PNG + métricas (avanço, bearing, kerning básico) a partir de fonte licenciada, cobrindo pt-BR completo (á à â ã é ê í ó ô õ ú ç e maiúsculas, pontuação, dígitos, «» — …). Runtime só decodifica UTF-8 → codepoint → quad; **sem FreeType no aparelho**. Duas fontes (título gótico × leitura); até o autor escolher/licenciar, placeholder licenciado pelo mesmo pipeline, troca sem mudar código.
2. **Texto mínimo:** medir, quebrar linha por largura, alinhar (esq/centro/dir), escala a partir de 1920×1080 com mínimo legível (20 px em 1080p), cor/alpha/contorno/sombra. Desenho como quads texturizados no passe de overlay — requisito: **não rasterizar+enviar tela cheia em CPU a 60 fps** (quads de UI direto na GPU é o caminho; overlay em resolução lógica com upload só quando sujo é aceitável se medido e justificado; decisão final confrontada no spike, pacote 03).
3. **UI immediate-mode enxuta da camada de jogo** (não framework do motor): painel, rótulo, botão/lista com foco navegável por teclado/gamepad/toque, âncoras em cantos seguros + margem ≥48 px, escala 1920×1080 → 16:9, ~19,5:9 e retrato (aviso de paisagem pintado). Telas da fatia sobre isso: principal, pausa, opções, mapa/seleção, morte, vitória; caixa de diálogo (nome, texto com quebra, avançar, retrato opcional).
4. **Localização por chave desde o dia 1:** tabela CSV fonte → arquivo gerado `chave → pt-BR` (espaço p/ outros idiomas); código só referencia chave; validador acusa chave faltante/órfã e **texto embutido em imagem é proibido** (número de HUD nunca vira imagem fixa). Diálogos são dados (sequência de falas por chave), não strings em código. Strings literais atuais do HUD migram para chaves.
5. **Botões de toque como UI + entrada semântica:** direcional virtual à esquerda; ataque grande, pulo, esquiva, Slots 1–4 em arco à direita (os ícones **são** os botões) e **poção em botão próprio**; ≥64×64 px em 1080p, área de toque maior que o desenho; posição/tamanho/opacidade/espelhado configuráveis em dados e persistidos; só aparecem com toque; produzem as mesmas ações semânticas de teclado/gamepad (mover, pular, atacar, esquivar, slots 1–4, poção, pausa, confirmar/cancelar). A camada de toque em si (multitouch do SO) é provada no spike (pacote 03); aqui nascem layout, configuração e o contrato de ações — testáveis no desktop com ponteiro simulando dedo.

Fora do escopo mínimo: editor de UI, sistema de temas genérico, rich text complexo (só cor/ênfase inline se o diálogo da fatia exigir, e então o mínimo), loja/runas (telas posteriores).

## 3. Interface proposta

### 3.1 Strings (contrato de dados)

```csv
chave,pt-BR
menu.principal.jogar,Jogar
menu.pausa.continuar,Continuar
hud.pocao,Poção
dialogo.alaric.intro.01,"Ação nenhuma me trará de volta, Lúcifer."
chefe.guardiao_floresta,Guardião da Floresta
```

- Chave hierárquica estável; texto pode mudar sem tocar código. Placeholders nomeados (`{hits}`, `{nome}`) validados contra o uso.
- Pseudo-locale de teste gerado automaticamente (acentos + expansão ~40%) para provar quebra de linha e layout sem traduzir nada.

### 3.2 API mínima (C++)

```cpp
// Texto
struct TextStyle { FontId font; float size_px; Color color; /* contorno/sombra */ };
Vec2 measure_text(std::string_view utf8, const TextStyle&);
void draw_text(std::string_view utf8, Vec2 pos, Align align, const TextStyle&,
               float max_width_px = 0);  // quebra por largura quando max_width > 0

// Localização
std::string_view tr(std::string_view chave);          // chave faltante = erro visível em debug
void set_locale(std::string_view locale);             // troca sem recompilar gameplay

// UI immediate-mode (camada de jogo)
bool ui_button(Rect area, std::string_view chave_rotulo);  // foco teclado/gamepad/toque
void ui_panel(Rect area, PanelStyle estilo);               // moldura desenhada via atlas de UI
```

- UTF-8 inválido não quebra: substituto visível + contador de erro em debug; teste cobre.
- Foco: ordem declarada pela tela; confirmar/cancelar são ações semânticas; mouse/toque apontam o mesmo foco (sem dois estados divergentes).
- HUD da fatia refeito sobre texto/UI novos (vida/aura/slots/combo/barra do Guardião 65%/35%/poções), âncoras seguras — placeholder desenhado basta; arte final de moldura é outra frente, no mesmo atlas de UI.

### 3.3 Layout e toque (números que reprovam)

- Base lógica 1920×1080, escala proporcional; nenhum elemento importante a <48 px das bordas nem sobre a área central de combate; HUD ancorado nos cantos seguros em telas mais largas que 16:9.
- Botão de toque: desenho ≥64×64 px em 1080p (escala com a tela, nunca abaixo do equivalente físico legível), área de toque ≥ desenho + margem declarada; ataque é o maior; poção própria, fora do arco de slots, sem exigir abrir menu.
- Configuração persistida: tamanho (faixa declarada, ex. 0,8×–1,4×), opacidade, espelhado p/ canhotos, posição por arrastar no modo de edição — tudo em dados, com padrão sensato e "restaurar padrão".
- Gamepad Bluetooth e teclado produzem as mesmas ações; remapeamento de teclado/gamepad nas opções, persistido.

## 4. Critérios de aceite testáveis

1. Menu principal + pausa + caixa de diálogo de teste renderizam pt-BR com acentos corretos ("Ação", "Lúcifer", "poção", "Guardião da Floresta") headless (software) e no desktop — captura conferida, nenhum glifo faltante virando espaço.
2. Navegação completa sem mouse: teclado e gamepad percorrem foco, confirmam e cancelam em todas as telas da fatia; toque simulado (ponteiro) aciona os mesmos botões.
3. Troca de idioma de teste pt-BR → pseudo-locale sem recompilar gameplay; quebra de linha e layout sobrevivem à expansão de ~40% sem estourar painel/área segura.
4. Validador de strings reprova chave faltante, chave órfã e placeholder divergente, com erro nomeado; nenhuma string literal nova de UI em código (busca textual no diff).
5. HUD da fatia sobre o sistema novo em 16:9 e ~19,5:9: âncoras seguras, texto ≥20 px em 1080p, combo/marcos e barra do Guardião 65%/35% legíveis; custo de frame da UI medido e sem upload de tela cheia por frame (ou com upload só-quando-sujo medido e justificado).
6. Botões de toque: layout padrão ≥64 px, configuração (tamanho/opacidade/espelhado) aplicada e persistida após reiniciar; ação de poção disparável por botão próprio, tecla e gamepad.
7. Fonte 5×7 restrita a debug/editor; HUD do jogo não a usa mais.

## 5. Testes exigidos

- Novos testes em `ctest`: decodificação UTF-8 (válido, acentuado, inválido), medida/quebra de linha/alinhamento, tabela de strings (chave presente/faltante/placeholder), foco/navegação de UI (sequência de ações semânticas), escala/âncora em 16:9 e ~19,5:9, persistência de configuração de toque/idioma.
- **`ctest` sem regressão, bloqueante: total de checks ≥ 7.625** (ou ≥ total real do bootstrap) e 0 falhas, presets da CI.
- Smoke headless dos executáveis existentes; captura headless das telas de teste como evidência.

## 6. Prompt pronto para colar no Google Antigravity

```text
Você vai implementar a extensão mínima de texto/UI/menus/localização do
motor Umbra25D (repo Blvckbirdie/umbra25d, C++23, Vulkan 1.3) para o jogo
Blood Song, em pt-BR com acentos. Não implemente gameplay nem arte final.
Siga exatamente esta ordem:

1) BOOTSTRAP PRIMEIRO, sem codar: confirme no código e reporte com
arquivo:linha — commit-base/divergência de versão (1.1.1 × 1.1.0), build
release limpo, total real do ctest (piso bloqueante ≥7.625 checks);
fonte bitmap 5×7 (src/rhi/HudRenderer.cpp e duplicata no editor) e como
acentos quebram; o que o HudRenderer desenha hoje e suas strings
literais; caminho do overlay RGBA8 tela cheia rasterizado em CPU e
enviado à GPU todo frame, com custo medido; CharacterInput atual e
ausência de ações de menu/slots/poção/pausa/remapeamento; GameFlowState;
onde persistem idioma/configurações no save versionado. Divergência com
este enunciado: registre e pare para reportar.

2) EXTENSÃO MÍNIMA (nada além):
a) Fonte-atlas gerada offline (ferramenta de build): atlas PNG + métricas
a partir de fonte licenciada placeholder, cobrindo pt-BR completo
(áàâãéêíóôõúç maiúsculas/minúsculas, pontuação, dígitos). Runtime só
decodifica UTF-8 → codepoint → quad texturizado (mesmo caminho de quad
do flipbook/uv_rect); sem FreeType no aparelho. Duas fontes: título
gótico e leitura.
b) Texto mínimo: medir, quebrar linha por largura, alinhar
esq/centro/dir, escala a partir de 1920×1080 com mínimo de 20 px em
1080p, cor/alpha/contorno. UI desenhada como quads na GPU — proibido
rasterizar+enviar tela cheia em CPU a 60 fps (upload só-quando-sujo só
se medido e justificado no relatório).
c) UI immediate-mode enxuta na camada de jogo: painel, rótulo,
botão/lista com foco por teclado/gamepad/toque, âncoras em cantos
seguros (margem ≥48 px), escala 1920×1080 responsiva (16:9, ~19,5:9,
retrato com aviso de paisagem). Telas: principal, pausa, opções,
mapa/seleção, morte, vitória e caixa de diálogo (nome, texto com quebra,
avançar, retrato opcional). HUD da fatia refeito sobre isso: retrato,
vida, barra de aura, combo (marcos 10/25/50/100), Slots 1–4 com véu de
recarga, barra do chefão com marcas 65%/35%, poções.
d) Localização por chave desde o dia 1: CSV fonte → arquivo gerado
chave → pt-BR, placeholders nomeados, validador que reprova chave
faltante/órfã/placeholder divergente; código só referencia chave;
diálogos são dados por chave; texto em imagem é proibido; migrar as
strings literais atuais do HUD para chaves; pseudo-locale de teste
(acentos + ~40% de expansão) gerado automaticamente.
e) Ações semânticas únicas (mover, pular, atacar, esquivar, slots 1–4,
POÇÃO em ação própria, pausa, confirmar, cancelar) produzidas por
teclado, gamepad e botões de toque virtuais: direcional à esquerda;
ataque grande, pulo, esquiva, Slots 1–4 em arco à direita (ícones são os
botões) e poção em botão próprio; desenho ≥64×64 px em 1080p, área de
toque maior que o desenho; tamanho/opacidade/espelhado p/ canhotos
configuráveis em dados e persistidos; botões só aparecem com toque.
Gameplay/UI nunca leem GLFW/dedo direto. (Multitouch do SO é provado no
spike mobile; aqui o toque é testável com ponteiro simulando dedo.)

Fora de escopo: editor de UI, temas genéricos, loja/runas, arte final de
molduras (placeholder desenhado no atlas de UI basta), gameplay.

3) ACEITE (todos, com evidência): menu+pausa+diálogo com "Ação",
"Lúcifer", "poção", "Guardião da Floresta" corretos, headless e desktop;
navegação completa sem mouse (teclado e gamepad) e por toque simulado;
troca pt-BR → pseudo-locale sem recompilar gameplay, sem estourar
layout; validador reprova os casos ruins nomeados e não há string
literal nova de UI no diff; HUD em 16:9 e ~19,5:9 com âncoras seguras e
custo de frame da UI medido sem upload de tela cheia por frame; botões
de toque ≥64 px configuráveis e persistidos, poção disparável por botão
próprio/tecla/gamepad; fonte 5×7 só em debug/editor.

4) TESTES: novos no ctest para UTF-8 (válido/acentuado/inválido),
medida/quebra/alinhamento, tabela de strings, foco/navegação, escala/
âncora e persistência de configuração. ctest SEM REGRESSÃO bloqueante:
total ≥7.625 checks (ou ≥ total real do bootstrap), 0 falhas. Smoke
headless antes/depois, com capturas das telas de teste.

Entregue: relatório do bootstrap (incl. custo do overlay), diff, saída do
ctest (total antes/depois), capturas headless das telas acentuadas,
números de custo de frame da UI e lista do fora de escopo. Não altere
cânone nem números de gameplay.
```

## 7. Pendências do autor ligadas a este pacote

- Escolher/licenciar as duas fontes (título gótico × leitura) — placeholder licenciado até lá, troca pelo mesmo pipeline.
- Confirmar marcos de combo 10/25/50/100 como fonte única (divergência guia × prompt do HUD já registrada).
- Telas faltantes além da fatia (loja, runas, controles detalhada) — fora deste pacote.
