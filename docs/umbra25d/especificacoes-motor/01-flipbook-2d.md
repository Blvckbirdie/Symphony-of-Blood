# Pacote 01 — Flipbook 2D no Umbra25D (Marco 0, issue nº 3)

**Objetivo:** arte gótica desenhada à mão animada em tela a 60 fps, orientada a dados (atlas + sidecar), sem tocar no gameplay. É a lacuna bloqueante nº 1: hoje `flipbook` tem 0 ocorrências e o Vulkan desenha sprite como um quad por texel em CPU.

**Cânone de animação que o formato precisa servir:** 1 GIF por movimento casado ao controle que o dispara; folha de **12 quadros** por movimento; **proporção travada** (mesmo tamanho do personagem em todos os quadros); micromovimentos entre poses-chave; hierarquia de **517 GIFs** (9 principais × 20+ = 180; 14 chefões × ~8 = ~112; 45 lacaios × 5 = 225); GIF é prévia de timing, **folha transparente é a fonte** para o motor; cadências irregulares por movimento (idle ~8 fps, andar ~10, correr ~14, esquiva/golpes 16–18, Ultimate ~14 — reprodução, não desenhos únicos obrigatórios); dano localizado (região/ferida conforme força, ângulo e ponto de impacto); 60 fps, 1920×1080 responsivo, Android, iOS e PC jogáveis.

---

## 1. Bootstrap / inventário de APIs reais (antes de codar qualquer linha)

Confirmar no código atual do `Blvckbirdie/umbra25d` e registrar em relatório curto (arquivo:linha), corrigindo o inventário se divergir:

1. Commit-base e versão: CMake declara 1.1.1 × cânone 1.1.0 (`CMakeLists.txt:4`, `CHANGELOG.md:7-9`) — fixar o commit-base do trabalho e registrar a divergência, sem "corrigir" em silêncio.
2. Build limpo (`release`) e `ctest --preset release`: total real de checks (esperado ≥9.848) — esse total vira o piso bloqueante deste pacote.
3. `SpriteDrawCmd` (`include/umbra/rhi/Rhi.hpp:36-46`): campos reais (posição/tamanho/z/flip/alpha/ghost) e confirmar ausência de retângulo UV.
4. Caminho texel-a-texel no Vulkan (`src/rhi/VulkanSwapchain.cpp:2091-2163`; idem `VulkanBackend.cpp:1879+`): passo 2 se ≥48×48, descarte alpha<0,35, mesmo vertex buffer da geometria. Medir vértices/frame de um sprite 512×512 de teste.
5. Shader texturizado dormente `shaders/gbuffer_sprite25d.vert` (`uUvRect`): compila para SPIR-V mas nunca é carregado (`VulkanBackend.cpp:1369-1376`) — confirmar se é reaproveitável ou se o passe atual (5 passes, HDR RGBA16F) pede shader novo no mesmo estilo.
6. `PngCodec` (`include/umbra/assets/PngCodec.hpp:13-54`; `src/assets/PngCodec.cpp:924-1021`): carrega PNG RGBA8 e monta `MultiLayerSprite25D` (albedo obrigatório; normal/DRMO/emissive opcionais). Confirmar limites (tamanho máx., formatos de cor, alpha) para atlas até 2048×2048.
7. `MultiLayerSprite25D` (`include/umbra/art/Art25D.hpp:53-97`) e `BakedSpriteSheet25D` (`include/umbra/art/Baker3Dto25D.hpp:25-60`): o que existe de sprite estático e de tira de quadros do baker 3D (`extract_frame` copia quadro) — reaproveitar tipos, não o fluxo 3D.
8. ECS (`include/umbra/ecs/Ecs.hpp:57-604`): como registrar componente novo e iterar; notar que hoje o ECS é quase decorativo em gameplay (`apps/game/main.cpp:396-473`) — o flipbook nasce como componente de verdade.
9. Relógio: simulação 120 Hz determinística (`include/umbra/core/EngineLoop.hpp`, `Physics2D.hpp`) — o player de animação avança em ticks de 120 Hz, nunca em tempo de parede solto.
10. Backend software (`SoftwareRefBackend.cpp:636-675`): como rasteriza sprite (bilinear em CPU) — é o caminho headless/CI do aceite visual.

**Portão do bootstrap:** relatório com os 10 itens confirmados/divergentes + total real do `ctest`. Sem isso, não codar.

## 2. Menor extensão possível

Quatro peças, nada além:

1. **Dados de clip (arquivo, não código):** atlas PNG (albedo; normal/DRMO/emissive opcionais, via `PngCodec`) + sidecar JSON versionado com quadros, pivô, timing, loop e eventos (§3). Atlas ≤2048×2048 (orçamento mobile já registrado), por grupo (herói, inimigos do estágio, chefão, cenário, UI).
2. **Tipos mínimos** em `include/umbra/art/Flipbook.hpp` (ou equivalente na costura `art`): `FlipbookClip` + `FlipbookPlayer` determinístico em ticks de 120 Hz, componente ECS registrável, **sem alocação no tick**.
3. **Desenho texturizado de verdade:** `uv_rect` (offset+escala) no `SpriteDrawCmd` e **um quad texturizado por sprite** nos backends Vulkan e software (amostrar sub-retângulo). **Correção do bootstrap (2026-12-24):** o `gbuffer_sprite25d` NÃO é drop-in — espera 3 MRTs deferred e o pipeline ativo é Forward+ HDR single-attachment; o shader de flipbook é novo, no estilo `vk_*`, reaproveitando só o conceito de `uUvRect`, com cache de textura por atlas. O caminho texel-a-texel fica só para sprites procedurais pequenos/legado, com teto explícito de vértices e aviso em log quando excedido.
4. **Conversor GIF/folha → atlas+sidecar** como ferramenta offline (não runtime): recebe a folha transparente de 12 quadros (fonte) ou o GIF de prévia (timing), valida proporção travada/canvas/pivô contra o manifesto e emite atlas+sidecar. Runtime nunca decodifica GIF.

Fora do escopo mínimo: blend entre clips, IK 2D, editor de animação, crossfade (se um dia necessário, é troca de alpha entre dois quads — depois).

## 3. Interface proposta

### 3.1 Sidecar (contrato de dados, versionado)

```json
{
  "version": 1,
  "clip": "alaric_ataque_neutro_1",
  "subject": "alaric",
  "movement": "ataque_neutro_1",
  "control": "ataque (neutro)",
  "atlas": "alaric.png",
  "canvas": [512, 512],
  "pivot": [0.5, 1.0],
  "loop": "once",
  "frames": [
    {"rect": [0, 0, 512, 512], "duration_ticks": 10,
     "events": [{"name": "hit_on"}],
     "sockets": {"weapon": [318, 210]},
     "hurt_regions": [{"id": "torso", "rect": [190, 150, 120, 180]}]}
  ]
}
```

Regras do formato:
- `loop`: `loop` | `once` | `ping_pong`. `duration_ticks` em ticks de 120 Hz (duração por quadro, não fps global — cadência irregular é cânone; 12 quadros é o padrão da folha, mas o formato aceita N quadros).
- `rect` em pixels do atlas (grade regular ou retângulos livres — o conversor emite retângulos; grade é só atalho de autoria). Margem de segurança de 16 px no canvas para rastros não cortarem; golpes largos usam canvas estendido declarado.
- `pivot`: centro da base dos pés (0,5 × 1,0) para terrestres; centro do corpo para voadores. Personagem olha para a direita; o jogo espelha (`flip` já existe no comando de desenho) — sockets e regiões espelham junto.
- `events` nomeados por quadro: ex. `hit_on`/`hit_off` (janela ativa do golpe), `footstep`, `invulnerable_on/off`. Evento é dado; quem reage é o combate/áudio.
- `sockets` por quadro (arma, mão, boca): ponto em pixels do canvas — serve a rastro, projétil e efeito preso ao corpo.
- `hurt_regions` por quadro (dano localizado, §3.3): retângulos nomeados (`cabeca`, `torso`, `braco_arma`, `pernas`, `asas`…) no espaço do canvas.
- Validador offline reprova: proporção destravada (canvas muda entre quadros do mesmo clip), quadro fora do atlas, duração ≤0, evento/socket/região sem nome, clip sem `control` (1 GIF por movimento casado ao controle é cânone — clip órfão de controle não entra).

### 3.2 API mínima (C++)

```cpp
// include/umbra/art/Flipbook.hpp — nomes finais seguem o estilo do motor
struct FlipbookFrame { UvRect uv; uint32_t duration_ticks; /* eventos/sockets/regiões por índice */ };
struct FlipbookClip  { /* quadros, loop, pivô, canvas, atlas id */ };

class FlipbookPlayer {           // componente ECS, sem alocação no tick
 public:
  void play(const FlipbookClip& clip, bool restart = true);
  void pause(); void resume();
  void set_speed(float scale);   // slow-mo/hitstop sem quebrar determinismo de eventos
  void tick();                   // 1 tick de 120 Hz; dispara eventos do quadro entrado
  const FlipbookFrame& current_frame() const;
  bool finished() const;         // clip "once" terminou (cancelamento/encadeamento lê daqui)
};
```

- Determinístico: mesma sequência de ticks ⇒ mesmo quadro e mesmos eventos (teste unitário prova).
- Cancelamento sem corte abrupto é regra de arte/combate: o player expõe quadro atual e `finished()`; quem decide cancelar é o estado do personagem, não o player.
- Desenho: `SpriteDrawCmd` ganha `uv_rect` + referência de textura/atlas; sprite flipbook = **6 vértices**, independente do tamanho da arte.

### 3.3 Dano localizado por frame (se aplicável — e é)

O cânone pede o boneco mostrando onde tomou o dano (região, ferida e sangramento conforme força, ângulo e ponto de impacto; hitstop/knockback seguindo o ângulo). O flipbook não desenha ferida sozinho; ele entrega o dado que torna isso possível:

1. Cada quadro declara `hurt_regions` (§3.1). Ao registrar um hit, o combate resolve o ponto de impacto (mundo → canvas do quadro atual, respeitando flip/pivô) para uma região nomeada e emite evento de dano com `{regiao, forca, angulo, ponto}`.
2. A reação visual mínima desta extensão: trocar para o clip de dano correspondente e posicionar efeito de impacto (flash/partícula pintada) no ponto/região — sem exigir arte de ferida por região nesta etapa.
3. Arte de ferida por região (overlay por região × severidade) é camada posterior sobre o mesmo dado; o **grau de sangue já está decidido** (`docs/decisoes-2026-12-24/grau-de-sangue.md`, escala S0–S4, overlay sobre sprite limpo) — o mecanismo nasce compatível com essa escala.
4. Teste: hit sintético em ponto conhecido de quadro conhecido resolve para a região esperada, inclusive espelhado.

### 3.4 Orçamento 60 fps (o número que reprova)

- **Vértices:** 6 por sprite flipbook (contra ~157 mil do caminho texel-a-texel para um 512×512). Cena de referência da fatia: herói + até 12 lacaios + chefão + projéteis/VFX — teto proposto: ≤ 2.000 sprites flipbook/frame (12 mil vértices), folga enorme; o gargalo passa a ser fill-rate de overdraw, medido no spike mobile (pacote 03).
- **Draw calls:** agrupar por atlas (1 bind por atlas por passe); teto proposto ≤ 32 binds de atlas/frame na cena de referência.
- **CPU:** avanço de players sem alocação; nenhum decode de PNG/GIF em runtime de gameplay (atlas carregado na entrada da fase/área).
- **Memória:** atlas ≤2048×2048 RGBA8 = 16 MB descomprimido por atlas, carregado como textura RGBA8 direto — **nunca** via `load_multilayer_sprite_png`, que expande para 56 B/px (~234,9 MB num atlas 2048×2048, validado no bootstrap); orçamento da fatia: herói + estágio 1 + chefão + UI ≤ 4 atlas residentes (64 MB) — compressão de textura (ASTC/BC) é decisão posterior medida no spike, não presumida.
- **Frame:** P95 ≤ 16,7 ms na cena de referência desktop; o mesmo recorte é medido em aparelho no pacote 03.

## 4. Critérios de aceite testáveis

1. Clip de teste de 12 quadros (placeholder no formato final, ex. silhueta do Alaric) toca em `loop`, `once` e `ping_pong` com eventos disparando nos ticks exatos declarados — teste unitário determinístico, sem janela.
2. Mesmo clip renderiza headless (backend software) e no swapchain Vulkan desktop, com pivô no chão (sem deslize/flutuação) e flip espelhando sockets/regiões.
3. Contagem de vértices por sprite flipbook = 6, medida por contador do RHI em teste, independente de o quadro ser 256×256 ou 1024×1024.
4. Conversor: folha transparente de 12 quadros → atlas+sidecar válidos; folha com proporção destravada ou clip sem `control` é reprovada com erro nomeado.
5. Dano localizado: hit sintético resolve região correta (§3.3.4) e emite evento com força/ângulo/ponto.
6. Cena de referência (herói + 12 lacaios placeholder animados + fundo) a 60 fps sustentados no desktop, P95 de frame ≤16,7 ms, registrado em relatório.
7. Caminho legado texel-a-texel continua funcionando para sprites procedurais pequenos, com teto de vértices e aviso — nenhuma regressão visual nos executáveis existentes (smoke headless).

## 5. Testes exigidos

- Novos testes em `ctest` para: avanço de quadro/duração irregular, loop/once/ping-pong, eventos por tick, `finished()`, velocidade (slow-mo), validação de sidecar (casos bons e ruins), resolução de região de dano (normal e espelhado), contagem de vértices do comando com `uv_rect`.
- **`ctest` sem regressão, bloqueante: total de checks ≥ 9.848** (ou ≥ total real registrado no bootstrap, se maior/divergente com explicação) e 0 falhas, nos presets que a CI já cobre (Linux GCC/Clang/ASan, Windows MSVC, sem editor).
- Smoke headless dos executáveis existentes antes/depois.

## 6. Prompt pronto para colar no Google Antigravity

```text
Você vai implementar a extensão mínima de flipbook 2D do motor Umbra25D
(repo Blvckbirdie/umbra25d, C++23, Vulkan 1.3, ECS, física 120 Hz) para o
jogo Blood Song. Não implemente gameplay. Siga exatamente esta ordem:

1) BOOTSTRAP PRIMEIRO, sem codar: confirme no código e reporte com
arquivo:linha — commit-base e divergência de versão (CMake 1.1.1 × cânone
1.1.0); build release limpo; total real de checks do ctest (esperado
≥9.848, esse total vira piso bloqueante); campos reais de SpriteDrawCmd
(include/umbra/rhi/Rhi.hpp) e ausência de retângulo UV; caminho de desenho
de sprite texel-a-texel no Vulkan (src/rhi/VulkanSwapchain.cpp) com
vértices/frame medidos para um sprite 512×512; estado do shader dormente
shaders/gbuffer_sprite25d.vert (uUvRect); limites do PngCodec para atlas
até 2048×2048; como registrar componente no ECS; relógio de 120 Hz.
Se algo divergir deste enunciado, registre a divergência e pare para
reportar antes de prosseguir.

2) EXTENSÃO MÍNIMA (nada além):
a) Dados: atlas PNG (albedo; normal/DRMO/emissive opcionais via PngCodec,
≤2048×2048) + sidecar JSON versionado por clip: subject, movement,
control (obrigatório — 1 GIF por movimento casado ao controle), canvas,
pivot (0.5,1.0 terrestres; centro p/ voadores), loop (loop|once|ping_pong)
e frames[] com rect no atlas, duration_ticks (ticks de 120 Hz, duração
irregular por quadro), events nomeados (hit_on, footstep...), sockets
(weapon x,y) e hurt_regions nomeadas por quadro. Folha padrão de 12
quadros, proporção travada entre quadros do mesmo clip.
b) Tipos em include/umbra/art/Flipbook.hpp: FlipbookClip e
FlipbookPlayer determinístico em ticks de 120 Hz (play/pause/resume/
set_speed/tick/current_frame/finished), componente ECS registrável, sem
alocação no tick.
c) Desenho: adicione uv_rect ao SpriteDrawCmd e um caminho de UM quad
texturizado por sprite (6 vértices) nos backends Vulkan (cache de textura
por atlas, agrupando binds por atlas) e software (sub-retângulo). O
caminho texel-a-texel fica só para sprites procedurais pequenos, com teto
explícito de vértices e aviso em log.
d) Ferramenta offline conversora folha transparente/GIF de prévia →
atlas+sidecar, com validador que reprova proporção destravada, quadro
fora do atlas, duração ≤0 e clip sem control. Runtime nunca decodifica GIF.
e) Dano localizado (mecanismo, sem arte de ferida): resolver ponto de
impacto no quadro atual (respeitando flip/pivô) para a hurt_region
nomeada e emitir evento {regiao, forca, angulo, ponto}.

Fora de escopo: blend entre clips, IK 2D, editor de animação, gameplay,
arte final. Placeholder no formato final basta.

3) ACEITE (todos, com evidência): clip de teste de 12 quadros em
loop/once/ping_pong com eventos nos ticks exatos (teste unitário
determinístico); render headless (software) e no swapchain com pivô
correto e flip espelhando sockets/regiões; vértices por sprite = 6
medidos por contador, independente do tamanho do quadro; conversor
aceita folha válida e reprova os casos ruins nomeados; hit sintético
resolve a região de dano correta (normal e espelhado); cena de
referência (herói + 12 lacaios placeholder animados) a 60 fps, P95 de
frame ≤16,7 ms no desktop, com números no relatório.

4) TESTES: testes novos no ctest para avanço/duração irregular, modos de
loop, eventos, finished, set_speed, validação de sidecar, região de dano
e vértices com uv_rect. ctest SEM REGRESSÃO é bloqueante: total de checks
≥9.848 (ou ≥ total real do bootstrap) e 0 falhas. Smoke headless dos
executáveis existentes antes/depois.

Entregue: relatório do bootstrap, diff da extensão, saída do ctest
(total antes/depois), números de vértices e frame time da cena de
referência, e lista do que ficou fora de escopo. Não altere cânone,
números de gameplay nem o caminho legado além do teto de vértices.
```

## 7. Pendências do autor ligadas a este pacote

- Grau de sangue/ferida em tela (teto visual do dano localizado) — antes da produção em escala dos 517 GIFs.
- Cadência de exibição do GIF de prévia por movimento (declarada no manifesto/sidecar, sem número global) — o formato já suporta; falta a tabela por movimento do Alaric.
- Destino de `games/umbra_descent/` (não reaproveitar campanha/combate sem auditoria).
