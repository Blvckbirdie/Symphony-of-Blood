# 01 — Aparelhos de referência e pisos (Android, iPhone, PC)

> **Decisão sob delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.” Valores travados para implementação/playtest; **reversível pelo autor** a qualquer momento. Plataformas finais: **Android + iOS + PC jogáveis** (supera a nota anterior de PC só como bancada). Base numérica: `calculo-hits-hp.md` (DPS de contato 24,8; 2,73 hits contados/s; janela de combo 1,6 s; dano ×1→×3,65; HP 100→260; poção menor 35%).


## Decisão (tabela fechada)

| Plataforma | Mínimo (piso de loja) | Referência (valida spike/portão) | Alvo |
|---|---|---|---|
| **Android** | Android 13+, **Vulkan 1.3** conformante, SoC classe Dimensity 1080 / Exynos 1380 / Snapdragon 778G, GPU Mali-G68 / Adreno 642L ou superior, **6 GB RAM**, tela ≥1080p paisagem. Aparelho-piso nomeado: **Galaxy A34 5G (6 GB)** | **Galaxy A54 5G (8 GB, Exynos 1380, Mali-G68, 1080×2340)** + segundo aparelho de outra GPU: **Pixel 7a (Tensor G2, Mali-G710, 8 GB)** | **60 fps** a 1920×1080 interno (resolução dinâmica 0,75–1,0×; piso dinâmico 1440×810) |
| **iOS** | **iPhone 12 (A14, 4 GB)**, iOS 17+, Metal (via MoltenVK ou backend Metal — bootstrap confirma; requisito funcional = mesmo conjunto de recursos do Vulkan 1.3 usado, sem inventar capacidade) | **iPhone 13 (A15, 4 GB)**; validação extra em iPhone 15 ou superior se disponível | **60 fps**, interno 1920×1080 dinâmico 0,75–1,0×; no mínimo, piso dinâmico 1440×810 |
| **PC** | Windows 10/11 64-bit, CPU i5-8400 / Ryzen 5 2600, **8 GB RAM**, GPU **GTX 1050 Ti / RX 560 (4 GB) com Vulkan 1.3**, SSD, 4 GB livres | Recomendado: i5-12400 / Ryzen 5 5600, **16 GB**, **RTX 3060 / RX 6600**, SSD NVMe. Handheld de referência: **Steam Deck** (Vulkan/RDNA2) | Mínimo: **1080p60** preset baixo. Recomendado: **1080p60 alto / 1440p60 médio**. Sem teto de fps artificial (60/120/144+ conforme tela; simulação fixa desacoplada) |

## Justificativa (conta de orçamento)

- O jogo é 2.5D com sprites desenhados à mão: o gargalo é **fill-rate/transparência e CPU de simulação**, não geometria. Orçamento por frame a 60 fps = **16,67 ms**: simulação+IA ≤ **6 ms**, render CPU ≤ **3 ms**, GPU ≤ **10 ms** no aparelho de referência; no piso, GPU ≤ 14 ms com resolução dinâmica no piso.
- Tetos que sustentam esse orçamento (valem desde a fatia): atlas ≤ **2048×2048**, partículas de ambiente ≤ **150** simultâneas, draw calls ≤ **120**/frame, inimigos ativos conforme `max_ativos` das fases, memória residente ≤ **1,2 GB** no piso Android / ≤ **1,8 GB** na referência, pacote inicial ≤ **1,5 GB** (assets por estágio baixáveis à parte só se o autor decidir depois).
- **Vulkan 1.3 é o piso do motor** e não baixa por esta decisão: os SoCs nomeados já o reportam via driver; baixar para 1.1/1.2 exigiria reescrever caminho de render do Umbra25D e só se cogita se o spike medir exclusão relevante da base — reportar com números, não presumir.
- 6 GB no piso Android (não 4): com 4 GB o sistema mata o processo em suspensão com atlas de 2048 carregado; 6 GB é o mínimo que mantém save/retomada sem recarregar estágio inteiro. No iOS, 4 GB do A14 basta porque o orçamento de memória do processo é mais previsível — daí o teto de 1,2 GB acima.
- PC mínimo com GPU de 4 GB/2016–17: qualquer placa Vulkan 1.3 dessa classe sobra para 2.5D a 1080p; o piso real é CPU single-thread da simulação a 120 Hz de física — daí i5-8400/R5 2600 e não algo menor.

## Regras de validação (spike e portão)

1. **Emulador/simulador não valida spike nem portão** — só serve para build/UI. Desempenho, toque multitouch, temperatura e suspensão só contam em **aparelho físico** nomeado acima.
2. Critério de aceite por aparelho de referência, sessão de **30 min** contínua na fatia (fases 1–10): fps médio ≥ **58**, 1% low ≥ **45 fps**, p95 de frame ≤ **20 ms**, sem queda térmica que derrube a média dos últimos 10 min abaixo de **55 fps**, toque (mover+atacar+esquivar simultâneos) sem perda, suspensão/retomada (ligação, trocar de app) sem perder progresso.
3. No piso (A34/iPhone 12/PC mínimo): mesmo teste com fps médio ≥ **50** e resolução dinâmica podendo encostar no piso 1440×810 — abaixo disso, otimiza-se o jogo, não se sobe o piso em silêncio.
4. Se nenhum aparelho físico estiver disponível, o spike faz bootstrap e **para registrando a pendência** (não declara portão passado).
