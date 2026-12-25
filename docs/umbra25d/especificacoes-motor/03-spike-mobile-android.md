# Pacote 03 — Spike mobile Android / Vulkan + toque (Marco 0, issue nº 3; plano em issue nº 7)

> **Atualização 2026-12-24 17:44 -03 (decisão final do autor):** o jogo é jogável em **Android, iOS e PC**; PC **não** é só desenvolvimento/teste. Onde este documento diz "spike Android", leia-se spike **Android+iOS + verificação de PC jogável** como caminho crítico do Marco 0: Android via Vulkan, iOS com backend gráfico (Metal ou camada de tradução) confirmado com evidência no bootstrap, sem inventar capacidade do motor, e PC com janela redimensionável/tela cheia, teclado/gamepad remapeáveis, alt-tab sem perda de save e 60 fps no PC de referência. Toque é a entrada primária no mobile (gamepad Bluetooth opcional); teclado/gamepad são primários no PC. PC verde não valida mobile, e vice-versa. Ver `docs/decisoes-2026-12-24/plataforma-mobile.md`. (Nome do arquivo é histórico.)

**Objetivo:** provar ou refutar, **em aparelho real e com prazo fechado**, que o Umbra25D roda um recorte mínimo do Blood Song no Android — antes de investir na fatia vertical. Spike é experimento descartável com relatório; o que sobrevive são as costuras de plataforma e os números. Lacuna bloqueante nº 3: mobile está ausente por inteiro (`Android`/`touch`/`GameActivity`/`AAudio` = 0; sem ciclo de vida, empacotamento ou áudio mobile) e o render exige **Vulkan 1.3 + Dynamic Rendering + Synchronization2 + HDR RGBA16F**, piso alto de aparelho.

> **⚠ PENDENTE — decisão do autor:** aparelho Android de referência (modelo, versão do Android, GPU) e, se houver, um segundo aparelho mais fraco; e o piso mínimo aceitável caso Vulkan 1.3 exclua aparelhos fracos. **Sem aparelho real nomeado, o spike não começa** — emulador não valida GPU, térmica nem toque. Este pacote deixa os critérios escritos antes, como manda a regra fechada, para o autor só apontar o aparelho.

**Cânone de plataforma:** Android, iOS e PC jogáveis; 60 fps nas três; 1920×1080 responsivo (paisagem obrigatória no mobile; janela/tela cheia no PC); botões de toque virtuais configuráveis (≥64 px, pacote 02) **+ gamepad Bluetooth opcional** no mobile, teclado/gamepad remapeáveis no PC; ação de poção própria nas três; arte à mão via flipbook texturizado (pacote 01); texto pt-BR acentuado (pacote 02).

---

## 1. Bootstrap / inventário de APIs reais (antes de codar qualquer linha)

Confirmar no código atual do `Blvckbirdie/umbra25d` e registrar (arquivo:linha):

1. Commit-base, divergência 1.1.1 × 1.1.0, build `release` desktop limpo e total real do `ctest` (piso ≥9.848 checks) — o spike não pode regredir o PC; esse é o antes.
2. Janela/plataforma: `IWindow` + `GlfwWindow` (teclado/mouse/gamepad, superfície Vulkan via GLFW) e `HeadlessWindow` (`include/umbra/platform/Window.hpp:21-102`; `src/platform/Window.cpp:128-362`) — confirmar ausência de eventos de ciclo de vida, área segura/notch, orientação e diretórios do app.
3. Entrada: `CharacterInput` (`include/umbra/physics/Physics2D.hpp:41-49`) e onde GLFW é lido (`Window.cpp:198-251`) — o spike alimenta **ações semânticas** (pacote 02), nunca dedo/tecla direto no gameplay.
4. Vulkan: requisitos exatos e onde são exigidos — 1.3 obrigatório, `dynamicRendering`, `synchronization2`, HDR RGBA16F + D32, 5 passes, present FIFO/Mailbox/Immediate, `preTransform = caps.currentTransform` (`src/rhi/VulkanSwapchain.cpp:248-258,374-380,845,1296,1468,1547-1548`; `src/rhi/VulkanBackend.cpp:145-158,1054`); recriação de swapchain em resize (`VulkanSwapchain.cpp:1170-1443`) como base p/ perda/recriação de superfície.
5. Custos que o mobile não perdoa: sprite texel-a-texel (pacote 01 resolve) e overlay RGBA8 tela cheia em CPU ~8,3 MB/frame (pacote 02 resolve) — confirmar que o recorte do spike já usa quad texturizado e UI em quads; spike sobre o caminho antigo mede o gargalo errado.
6. Áudio: costura `AudioDevice` por backend (ALSA/WinMM/Null, `include/umbra/audio/AudioDevice.hpp:52-66`) — onde entra AAudio sem tocar no mixer (`Audio2D.hpp`).
7. Save/assets: `SaveData` CRC32 com escrita atômica (`include/umbra/game/GameSystems.hpp:52-117`) assumindo filesystem desktop — o que muda para diretório de dados do app e assets empacotados no APK.
8. Build: presets CMake/Ninja e backends opcionais (`CMakePresets.json`; `cmake/Backends.cmake`) — o que precisa ser desligado no Android (editor, hot-reload C-ABI via `dlopen`, baker, GLFW/ALSA/WinMM) e se `SdlGpuBackend.cpp` (92 linhas) é stub ou caminho aproveitável.
9. Shaders: os 10 `vk_*` carregados em runtime e como o SPIR-V é embarcado — confirmar que embarca no APK sem compilação em runtime no aparelho.

**Portão do bootstrap:** relatório dos 9 itens + **aparelho de referência nomeado pelo autor** (PENDENTE acima) com versão de Vulkan reportada pelo aparelho. Sem aparelho, para aqui.

## 2. Menor extensão possível (o que o spike deixa de permanente)

1. **Costura de plataforma:** estender `umbra::platform` com eventos de ciclo de vida (suspender/retomar/perda de superfície/foco), área segura, orientação e diretórios (dados do app, cache) — implementados no Android e exercitados no desktop (alt-tab usa o mesmo caminho).
2. **Entrada semântica única:** ações (mover, pular, atacar, esquivar/backdash, slots 1–4, **poção**, pausa, confirmar/cancelar, direção) produzidas por teclado, gamepad (incl. Bluetooth no Android) e **toque multitouch** com rastreio por dedo alimentando os botões virtuais configuráveis do pacote 02.
3. **Backend Android:** janela/superfície Vulkan via NDK (GameActivity ou NativeActivity — decidir no spike e registrar o porquê), áudio via AAudio atrás de `AudioDevice`, assets empacotados + save no diretório do app, build reproduzível (preset/toolchain NDK) gerando APK debug instalável; runtime sem editor e sem hot-reload.
4. **Níveis de qualidade declarados e medidos em aparelho** (não extrapolados do desktop): o que reduz primeiro — resolução interna, passes/bloom, partículas (teto mobile já registrado: ≤150 de ambiente), overlay — com o nível testado nomeado em cada medição.

Fora do spike: loja/publicação, arte final, fases 1–10, otimização fina, hot-reload/editor no aparelho. iOS **entra** no spike (backend Metal/camada de tradução confirmado com evidência, sem prometer além do medido) e o PC entra como plataforma jogável verificada, não como bancada. Gamepad Bluetooth: **verificação mínima** dentro do spike (parear e produzir ações) porque é cânone de controle; suporte completo (remapeamento fino, ícones por modelo) é posterior.

## 3. Escopo e passos do experimento

**Recorte jogável mínimo:** APK instala e abre em paisagem; cenário de teste com fundo/plataformas e **um personagem flipbook texturizado** (pacote 01) se movendo com física 120 Hz; HUD mínimo com texto pt-BR acentuado (pacote 02); botões de toque multitouch (mover + pular + atacar simultâneos; poção em botão próprio); um SFX e um loop de BGM; suspender/retomar (home, troca de app, ligação simulada) sem crash e com pausa; save gravado e relido após fechar/reabrir; medição de frame time, resolução real, temperatura/bateria em sessão de 10 min; vídeo curto do recorte.

1. **Pré-condições registradas:** aparelho de referência (PENDENTE-autor) + segundo aparelho mais fraco se houver; piso candidato declarado antes; critérios da §4 assinados antes de rodar.
2. **Build mínimo:** toolchain NDK + preset CMake Android; compilar `umbra_engine` sem editor/GLFW/ALSA/WinMM; registrar cada atrito (filesystem, threads, `dlopen`, SPIR-V embarcado).
3. **Plataforma:** Activity + janela/superfície, ciclo de vida completo, orientação/área segura, diretórios.
4. **Render:** instanciar o caminho Vulkan existente no aparelho. Se o aparelho não tiver Vulkan 1.3 + Dynamic Rendering + Sync2, **registrar o fato e o custo estimado das alternativas** (piso alto × caminho 1.1/1.0 com renderpass clássico × GLES) — não improvisar um segundo RHI dentro do spike sem decisão do autor.
5. **Entrada e áudio:** multitouch por dedo → ações semânticas; gamepad Bluetooth produzindo as mesmas ações; AAudio com SFX+BGM e comportamento em interrupção (chamada/fone).
6. **Medição:** frame time P50/P95/P99, draws/vértices, memória, 10 min contínuos (térmica/bateria), tempos de abertura e de retorno do suspend, resolução real e nível de qualidade de cada número.
7. **Relatório de decisão:** o que funcionou, o que quebrou, números, piso de aparelho recomendado, custo estimado do port completo e recomendação (seguir / ajustar piso / repensar render). Desktop: `ctest` verde ao final.

## 4. Critérios de sucesso / fracasso (escritos antes — não mover a trave depois)

**Sucesso (todos):**
- APK instala e abre em paisagem no aparelho de referência, a partir de build reproduzível por outra pessoa seguindo o relatório.
- Recorte jogável a **60 fps sustentados por 10 min** (P95 de frame ≤16,7 ms) na resolução e nível de qualidade declarados.
- Toque simultâneo de **3 pontos** sem perder ação (mover + pular + atacar); poção disparável pelo botão próprio; gamepad Bluetooth produz as ações semânticas.
- Flipbook texturizado animando com custo de vértices constante (6/sprite); texto pt-BR acentuado legível no aparelho.
- Áudio SFX+BGM sem cortes em uso normal; interrupção pausa/retoma sem crash.
- **Suspender/retomar 10×** sem crash, tela preta ou perda de save; save persiste após fechar e reabrir o app.
- **PC jogável:** build de PC abre fora do ambiente de desenvolvimento, janela redimensionável + tela cheia sem deformar o jogável, teclado e gamepad remapeáveis produzindo todas as ações, alt-tab/minimizar sem crash/perda de save, 60 fps sustentados no PC de referência.
- Relatório com números (frame P50/P95/P99, térmica/bateria no mobile, memória, tempos) e pisos recomendados de aparelho e de PC entregue.

**Fracasso (qualquer um):**
- Aparelho de referência não suporta o caminho Vulkan exigido e não há piso aceitável para o autor.
- Frame time ou térmica inviabilizam 60 fps no recorte mínimo mesmo no nível baixo de qualidade.
- Ciclo de vida instável (crash/perda de superfície sem recuperação).
- Build não reproduzível a partir do relatório.

Fracasso do spike **não mata o projeto — mata a hipótese** e força decisão do autor (piso de aparelho/PC, caminho de render alternativo) antes da fatia vertical. Resultado de uma plataforma não aprova nem reprova as outras. É exatamente para isso que ele está no Marco 0.

## 5. Testes exigidos

- Roteiro repetível do recorte (instalar → jogar → 3 toques → poção → gamepad → suspender/retomar 10× → save/reabrir) executável por outra pessoa no aparelho de referência, com resultado registrado item a item contra a §4.
- Testes novos em `ctest` para o que é testável fora do aparelho: mapeamento toque→ações semânticas (sequências sintéticas de dedos), eventos de ciclo de vida na costura de plataforma (desktop/headless), persistência de configuração/save no diretório injetado.
- **`ctest` sem regressão, bloqueante: total de checks ≥ 9.848** (ou ≥ total real do bootstrap) e 0 falhas no desktop ao final do spike — spike não regride o PC.
- Números de medição arquivados com aparelho, resolução e nível de qualidade nomeados; nenhum número sem contexto.

## 6. Prompt pronto para colar no Google Antigravity

```text
Você vai executar o spike Android+iOS + verificação de PC jogável do motor Umbra25D (repo
Blvckbirdie/umbra25d, C++23, Vulkan 1.3, ECS, física 120 Hz) para o jogo
Blood Song. Spike é experimento com prazo fechado e critérios escritos
antes: provar ou refutar que um recorte mínimo roda no Android e no
iOS e que o PC é jogável como produto (janela/tela cheia,
teclado/gamepad remapeáveis, alt-tab sem perda de save, 60 fps).
Não implemente gameplay, fases nem loja.

PRÉ-CONDIÇÃO: aparelho de referência nomeado pelo autor (modelo, Android,
GPU, versão de Vulkan reportada) — hoje PENDENTE. Sem aparelho real, faça
só o bootstrap (passo 1) e pare reportando a pendência. Emulador não
valida GPU/térmica/toque.

1) BOOTSTRAP PRIMEIRO, sem codar: confirme no código e reporte com
arquivo:linha — commit-base/divergência de versão (1.1.1 × 1.1.0), build
release desktop e total real do ctest (piso bloqueante ≥9.848 checks);
IWindow/GlfwWindow e ausência de ciclo de vida/área segura/orientação/
diretórios do app; onde GLFW é lido e o CharacterInput atual; requisitos
Vulkan exatos (1.3, dynamicRendering, synchronization2, HDR RGBA16F,
passes, present) e onde são exigidos; confirmação de que o recorte usa
flipbook texturizado (6 vértices/sprite) e UI em quads, não sprite
texel-a-texel nem overlay tela cheia em CPU; costura AudioDevice p/
AAudio; save CRC32 e o que muda p/ diretório do app/assets no APK; o que
desligar no Android (editor, hot-reload, baker, GLFW/ALSA/WinMM) e se
SdlGpuBackend é stub; como o SPIR-V embarca.

2) EXPERIMENTO (menor extensão que sobrevive): preset/toolchain NDK
gerando APK debug instalável a partir do mesmo C++; Activity
(GameActivity ou NativeActivity — decida e registre o porquê) com
superfície Vulkan, paisagem forçada, ciclo de vida completo
(suspender/retomar/perda de superfície/foco/área segura), diretórios de
dados/assets; costura de plataforma com esses eventos também exercitada
no desktop; entrada semântica única (mover, pular, atacar, esquivar,
slots 1–4, POÇÃO em ação própria, pausa, confirmar/cancelar) produzida
por toque multitouch com rastreio por dedo sobre botões virtuais
configuráveis ≥64 px, por gamepad Bluetooth e por teclado/gamepad no
desktop — gameplay nunca lê dedo/tecla/GLFW direto; AAudio atrás de
AudioDevice (SFX + loop de BGM, interrupção sem crash); save no
diretório do app persistindo após fechar/reabrir; níveis de qualidade
declarados (resolução interna, passes/bloom, partículas, overlay) com o
nível nomeado em cada medição. Recorte: fundo/plataformas + um
personagem flipbook texturizado com física 120 Hz + HUD mínimo com texto
pt-BR acentuado. Se o aparelho não tiver Vulkan 1.3 + Dynamic Rendering
+ Sync2, registre o fato e estime o custo das alternativas (piso alto ×
caminho Vulkan 1.1/1.0 × GLES) — NÃO improvise um segundo RHI sem decisão
do autor.

3) CRITÉRIOS (escritos antes, não mover a trave): SUCESSO = todos:
instala e abre em paisagem com build reproduzível; 60 fps sustentados
por 10 min (P95 de frame ≤16,7 ms) na resolução/qualidade declaradas;
3 toques simultâneos sem perder ação, poção pelo botão próprio, gamepad
Bluetooth produzindo ações; flipbook com vértices constantes e texto
acentuado legível; áudio sem cortes e interrupção sem crash;
suspender/retomar 10× sem crash/tela preta/perda de save; save persiste
após fechar/reabrir; relatório com números entregue. FRACASSO = qualquer
um: aparelho sem o Vulkan exigido e sem piso aceitável; frame/térmica
inviabilizam 60 fps no recorte mínimo mesmo em qualidade baixa; ciclo de
vida instável; build não reproduzível. Fracasso mata a hipótese, não o
projeto — reporte para decisão do autor antes da fatia vertical.

4) MEDIÇÃO E TESTES: frame time P50/P95/P99, draws/vértices, memória,
10 min contínuos (temperatura/bateria), tempos de abertura e retorno do
suspend, vídeo curto do recorte — sempre com aparelho, resolução e nível
de qualidade nomeados. Testes novos no ctest p/ mapeamento toque→ações,
eventos de ciclo de vida e persistência em diretório injetado. ctest SEM
REGRESSÃO no desktop ao final: total ≥9.848 checks (ou ≥ total real do
bootstrap), 0 falhas.

Entregue: relatório do bootstrap, relatório de decisão (o que funcionou/
quebrou nas três plataformas, números, pisos recomendados de aparelho
e de PC, custo estimado do port completo, recomendação seguir/ajustar
piso/repensar render), roteiro repetível do recorte, saída do ctest
antes/depois. Não altere cânone, não prometa iOS além da evidência,
não escale para fases antes da decisão do autor.
```

## 7. Pendências do autor ligadas a este pacote

- **Aparelhos de referência Android/iOS e PC de referência** (e segundo aparelho fraco, se houver) — bloqueiam o julgamento do spike (em resolução nesta rodada).
- Piso mínimo aceitável se Vulkan 1.3 excluir aparelhos fracos (decisão com os números do spike na mão).
- ~~iOS no lançamento ou Android primeiro~~ — **decidido**: Android, iOS e PC jogáveis no lançamento (autor, 2026-12-24 17:44 -03).
- Quem opera o Antigravity com acesso ao repo do motor e ao aparelho.

## Adendo do bootstrap (validação 2026-12-24)

Divergências confirmadas no Prompt 1 que entram neste spike como
trabalho explícito, não como surpresa:

1. **Flags de desligamento:** criar `UMBRA_ENABLE_HOT_RELOAD=OFF`
   (hoje `umbra_sample_module` e `ScriptHost.cpp`/`dlopen` não têm
   flag) e garantir editor/baker/GLFW/ALSA/WinMM fora dos builds
   Android/iOS. Leitura direta de GLFW existe também em
   `apps/editor/main.cpp` (desktop/editor, fora do mobile — registrar,
   não bloquear).
2. **SPIR-V embarcado:** os 10 `.spv` ativos hoje são arquivos soltos
   lidos via `std::ifstream`/`UMBRA_SHADER_SPV_DIR`; no mobile eles
   embarcam no binário/pacote do app (APK/AAB e bundle iOS), sem
   depender de diretório externo.
3. **iOS sem Metal/MoltenVK (0 ocorrências):** backend a definir
   antes do spike iOS. Proposta fundamentada para aprovação do autor:
   **MoltenVK** primeiro — reaproveita o pipeline Vulkan 1.3 e os
   shaders SPIR-V existentes, menor retrabalho; Metal nativo só se o
   spike provar limite concreto (desempenho/recursos) no iPhone de
   referência. Nada disso presume capacidade não medida: o spike
   valida nos aparelhos de referência já calculados
   (`docs/decisoes-2026-12-24/pendencias-resolvidas/01-aparelhos-referencia.md`:
   Android piso Galaxy A34 5G, referência A54/Pixel 7a; iPhone piso
   12, referência 13; PC mínimo GTX 1050 Ti/RX 560).
4. **Piso do ctest:** 9.848 checks (0 falhas), registrado no
   bootstrap; só pode subir.
