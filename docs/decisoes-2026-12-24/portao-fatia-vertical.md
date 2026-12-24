# Blood Song — Critérios do portão da fatia vertical (fases 1–10, Alaric)

**Decisão sob delegação do autor — 2026-12-24.** O autor delegou gerar os
critérios do portão da fatia vertical com base no estipulado. Este documento
fecha **o critério**; **o portão continua sendo decisão do autor na hora** —
ele joga, confere o roteiro da §8 e dá o veredito. Nenhum número aqui aprova
a fatia sozinho, e nenhum veredito de "passou" vale sem a palavra dele.

**Escopo do portão:** fatia vertical das fases 1–10 com Alaric, Guardião da
Floresta com 850 HP e limiares de 65%/35% invocando Galho-Vivo, combos longos
(lacaios 3–5 hits, chefão ~94 hits + invocados), janela de combo de 1,6 s,
Android + iOS + PC jogáveis (toque primário no mobile;
teclado/gamepad no PC; gamepad Bluetooth opcional no mobile), alvo de 60 fps, visual gótico desenhado à mão com
fidelidade total à imagem aprovada e grau de sangue conforme
`grau-de-sangue.md` (mesma pasta).

**Regra do portão:** enquanto não passar, **não se escala** — nada de produzir
as fases 11–151, os outros 4 heróis jogáveis ou os chefões restantes em cima
de uma base não validada. Correção dentro da fatia é livre; expansão, não.

---

## 1. Como o veredito funciona

Três resultados possíveis, registrados por escrito (§8.3):

- **PASSA** — todos os critérios obrigatórios das §2–§7 verdes **e** o autor
  aprova o feel no playtest. Libera escalar a produção.
- **PASSA COM CORREÇÕES** — nenhum bloqueante (§7), só itens toleráveis com
  lista fechada e prazo; reteste apenas do que foi corrigido, sem repetir o
  roteiro inteiro. Escalar só depois do reteste confirmar.
- **NÃO PASSA** — qualquer bloqueante, qualquer critério obrigatório vermelho
  ou o autor reprovar o feel, mesmo com métricas verdes. Volta para correção
  na fatia e novo playtest completo.

Feel é critério do autor e não se terceiriza: métrica verde com combate que
ele julgar sem graça, pesado ou ilegível é **NÃO PASSA**. Inversamente,
entusiasmo no playtest não apaga bloqueante técnico (crash, save corrompido,
fps abaixo do piso) — isso é, no máximo, PASSA COM CORREÇÕES se for tolerável
pela §7, senão NÃO PASSA.

## 2. Build instalável/executável (Android + iOS + PC)

Obrigatório, tudo verificável sem o ambiente de desenvolvimento ligado
(a build de PC é produto jogável, não build de bancada):

- [ ] **Android:** pacote instalável (APK de teste ou AAB em trilha interna)
      que instala e abre num aparelho físico Android, sem cabo, sem modo
      desenvolvedor e sem erro de assinatura.
- [ ] **iOS:** build instalável via TestFlight (ou equivalente) num iPhone
      físico, abre sem depender de conta de desenvolvedor do testador.
- [ ] **PC:** build executável/instalável que abre e joga num PC de
      referência fora do ambiente de desenvolvimento, em janela
      redimensionável e tela cheia, com teclado e gamepad remapeáveis,
      sem exigir mouse em combate.
- [ ] **Mesma versão nas três plataformas:** número de versão e hash/commit
      registrados no relatório do portão; conteúdo e números de combate
      idênticos (diferença só de empacotamento, entrada, janela/tela e
      otimização).
- [ ] **Offline:** joga do menu à fase 10 sem rede; nenhuma tela trava por
      falta de conexão.
- [ ] **Save íntegro:** progresso, opções (incl. sangue completo/reduzido/
      desligado) e desbloqueios persistem ao fechar e reabrir o app; matar o
      app no meio de uma fase não corrompe o save (volta ao checkpoint/menu).
- [ ] **Tamanho e instalação:** download/instalado registrado; teto de
      projeto da fatia ≤1 GB instalado. Acima disso, justificar asset a asset
      antes do veredito.
- [ ] **Interrupções:** ligação/notificação, minimizar e voltar, bloquear e
      desbloquear a tela — o jogo pausa e retoma sem travar, sem perder o
      combo por culpa do sistema e sem áudio duplicado.

## 3. Conteúdo completo: fases 1–10 jogáveis de ponta a ponta

- [ ] **Travessia completa:** um jogador começa na fase 1 e termina a fase 10
      numa única instalação, só com o que o jogo ensina — sem comando de
      desenvolvedor, sem pular fase, sem item externo.
- [ ] **Alaric completo na fatia:** idle, andar, correr, pular, double jump,
      cair, dash, dash aéreo, esquiva/backdash com i-frames, neutros N-N-N,
      cima/lançador, frente/investida, baixo/esmagamento, pós-dash,
      pós-esquiva, aéreo, Slots 1–4/Ultimate, dano, morte, respawn, entrada e
      vitória — todos disparáveis pelo controle correspondente, sem corte
      abrupto entre movimentos e com fidelidade à imagem aprovada.
- [ ] **Ensinar jogando:** cada controle novo é apresentado antes de ser
      exigido; nenhum trecho das fases 1–9 exige técnica ainda não ensinada.
- [ ] **Lacaios da fatia:** os 7 tipos previstos aparecem com idle, andar,
      atacar, dano e morte; HP na faixa calculada (comum 3–5 hits, suporte
      6–8, elite 11–15) — conferir por telemetria, não por impressão.
- [ ] **Guardião da Floresta (fase 10):** 850 HP; aos **65%** e aos **35%**
      muda de fase e **invoca Galho-Vivo**, uma vez por limiar, sem invocação
      infinita nem limiar pulado por Ultimate (Ultimate = 60 de dano, 7,1% do
      HP — não pode atravessar um segmento de 30% sozinho). Marcas de ferida
      dos limiares aparecem conforme `grau-de-sangue.md` §4.2.
- [ ] **Duração da luta do Guardião:** jogador que já venceu uma vez fecha em
      **76–114 s** (alvo 95 s ±20%); primeiras tentativas até ~140 s sem virar
      esponja. Fora da banda, corrige-se **só o HP** pela fórmula do cálculo
      hits×HP §3 e retesta-se a luta — não se mexe em dano, janela e HP ao
      mesmo tempo.
- [ ] **Hits da luta:** ~94 hits contados no Guardião, ~110 contando os
      Galhos invocados; marco de **100 hits alcançável** na luta. Não se cobra
      200 hits na fatia — teto honesto de fase encadeada é ~70 nas fases 8–9 e
      200 é meta de Estágio 4–5 (cálculo hits×HP §4.3).
- [ ] **Cenário do Estágio 1:** floresta densa → pântano legíveis, parallax sem
      deformar o jogável, personagem sempre legível contra o fundo em tamanho
      real de celular, HUD completo (vida, aura, combo com marcos 10/25/50/100,
      Slots 1–4, poções, barra do chefão com marcas de 65%/35%).

## 4. Feel do combate (mensurável + julgamento do autor)

Números travados conferidos por telemetria/registro de inputs; sensação
julgada pelo autor no playtest (§8). Os dois precisam passar.

- [ ] **Janela de combo de 1,6 s exata** (tolerância ±0,05 s), sem decay:
      acertar, reposicionar/esquivar e acertar de novo dentro da janela mantém
      o contador; passar de 1,6 s sem acerto zera. Contador some após a janela.
- [ ] **Direcionais reconhecidos:** cima/lançador, frente/investida e
      baixo/esmagamento saem pelo comando certo em ≥95% de 20 tentativas
      roteirizadas de cada um, no toque (mobile) e por teclado/gamepad (PC); erro sistemático (ex.: frente virando
      neutro) é bloqueante de feel.
- [ ] **Slots 1–3:** cooldowns 6 s/8 s/10 s e custo de aura do Slot 3 (15)
      conforme o cálculo; multi-tick contando certo (Slot 1 = 4 hits, Slot 2
      = 2, Ultimate = 8) sem multiplicar dano.
- [ ] **Ultimate:** barra de aura enche em ritmo de ~1 Ultimate por ~80 s de
      luta de chefão (1–2× no Guardião); dano 60 sem pular limiar; visual
      maior que qualquer outro golpe, sem esconder o Alaric.
- [ ] **Poção:** cura 35% do HP máximo (35 na fatia), uso em 0,7 s interrompível
      só por dano pesado; mínimo de 2 poções no checkpoint do chefão; beber na
      janela de punição é escolha real, não pausa grátis.
- [ ] **Impacto legível:** hitstop por grau de golpe (35 ms leve, 60 ms neutro
      3/direcional, 90 ms esmagamento/Slot, 140 ms Ultimate), knockback e
      ferida na região e no ângulo do acerto (dano localizado), número de dano
      agregado por swing, não por tick.
- [ ] **Gravidade e ar:** subida/descida assimétricas com peso Castlevania,
      coyote e buffer funcionando (pulo "perdoado" na borda), 2 golpes aéreos
      por pulo e juggle de 3–4 hits com lançador; sem deslize, flutuação ou
      penetração no chão.
- [ ] **Chefão nunca intocável por mais de 1,4 s** seguidos fora de transição
      de limiar (regra de ponte do cálculo §6.2): sempre há janela de punição,
      invocado para bater ou projétil alcançando — senão o combo morre por
      construção, não por erro do jogador.
- [ ] **Ninguém morre de um golpe** a partir de HP cheio; golpe pesado do
      Guardião ≤20% do HP do Alaric; ≥4 golpes pesados para cair.
- [ ] **Julgamento do autor registrado:** combate "tem peso", golpes se
      distinguem sem olhar o nome, variar golpes é mais gostoso que repetir um
      só. Reprovação aqui = NÃO PASSA, com o motivo anotado em uma frase.

## 5. Desempenho nas três plataformas (60 fps é o alvo, piso é critério)

Medido em hardware real, em combate real (arena densa das fases 8–9 e luta
do Guardião), com registro de frame time — não em emulador, não em menu.
Referências do portão: **pelo menos 1 Android e 1 iPhone físicos** da classe
intermediária atual (Android 6–8 GB de RAM / GPU da classe Snapdragon 7 ou
equivalente; iPhone da classe A14 ou superior) **e 1 PC de referência**
intermediário atual com GPU Vulkan 1.3 em 1080p, com modelo/GPU, sistema e
resolução anotados no relatório. Se o autor tiver um aparelho/PC-alvo
específico, ele entra como referência obrigatória adicional. Os pisos
abaixo valem nas três plataformas; bateria/temperatura valem no mobile.

- [ ] **FPS:** mediana de **60 fps** em combate nos aparelhos de referência;
      1% mais lento (1% low) ≥50 fps; nenhuma queda sustentada abaixo de
      45 fps por mais de 2 s fora de tela de carga/transição.
- [ ] **Frame time:** p95 ≤18 ms e p99 ≤25 ms em combate; nenhum frame acima
      de 50 ms durante luta (carga e transição de limiar exceptuadas e
      registradas). Engasgo visível repetido no mesmo trecho = defeito, mesmo
      com média boa.
- [ ] **Carga:** abertura a frio até o menu ≤8 s; entrada em fase ≤3 s;
      respawn/checkpoint ≤2 s. Tela de carregamento desenhada, sem tela preta
      muda acima de 1 s.
- [ ] **Memória:** pico ≤1,2 GB de RAM do processo em combate nos aparelhos de
      referência, sem fechamento pelo sistema em 30 min de sessão e sem
      crescimento contínuo entre fases (vazamento que obriga reiniciar é
      bloqueante).
- [ ] **Bateria e temperatura:** 30 min de jogo contínuo consomem ≤10% de
      bateria nos aparelhos de referência, sem aviso térmico do sistema e sem
      queda de desempenho por aquecimento maior que 10% entre os primeiros e
      os últimos 5 min. Aparelho quente a ponto de incomodar a mão reprova o
      item, mesmo sem throttle medido.
- [ ] **Partículas sob teto:** ambiente ≤150 simultâneas, aura ≤40 por golpe,
      sangue dentro do teto de `grau-de-sangue.md` §5 — conferido no pior
      momento (Ultimate em arena cheia), que é onde o fps costuma cair.

## 6. Controles (toque no mobile; teclado/gamepad no PC)

- [ ] **Layout completo:** direcional virtual à esquerda; ataque, pulo,
      esquiva e Slots 1–4 em arco à direita (ícones dos Slots são os botões);
      poção alcançável sem soltar o direcional por mais de um toque.
- [ ] **Tamanho e área:** desenho ≥64×64 px na base 1920×1080, área de toque
      maior que o desenho, nenhum elemento importante a menos de 48 px das
      bordas nem sobre a área central de combate; paisagem obrigatória, com
      aviso desenhado em retrato.
- [ ] **Multitoque real:** pelo menos 3 toques simultâneos funcionando
      (direcional + ataque + pulo/esquiva) sem cancelar um ao outro; botão
      nenhum fica "grudado" ao deslizar o dedo para fora.
- [ ] **Latência de entrada:** toque → resposta visual do golpe ≤100 ms nos
      aparelhos de referência (medido por captura de tela em câmera lenta ou
      telemetria de input); acima disso o combate parece pesado mesmo a 60 fps.
- [ ] **Configurável:** tamanho e opacidade dos botões e espelhamento para
      canhotos funcionam e persistem; botões só aparecem com toque, sem cobrir
      o cenário em repouso.
- [ ] **Acessibilidade mínima da fatia:** sangue completo/reduzido/desligado,
      redução de flashes e tamanho de botões funcionais e persistentes.
- [ ] **PC — teclado e gamepad completos:** todas as ações (mover, pular,
      atacar direcional, esquiva, Slots 1–4, poção em ação própria, pausa)
      executáveis só por teclado e só por gamepad, com remapeamento
      persistido, ícones de prompt trocando conforme o dispositivo em uso
      e navegação de menus completa sem mouse. Mouse é opcional em menus,
      nunca exigido em combate. Alt-tab/minimizar pausa e retoma sem
      corromper save nem duplicar áudio.
- [ ] **Gamepad Bluetooth no mobile (opcional):** pareia e produz as mesmas
      ações semânticas; o jogo é 100% jogável sem ele, só no toque.

## 7. Bugs: bloqueante × tolerável

**Bloqueante — qualquer um reprova o portão (NÃO PASSA):**

- Crash, travamento ou fechamento pelo sistema em qualquer ponto das fases
  1–10, reproduzível ou não, durante o playtest do portão.
- Save corrompido, progresso perdido ou opções que não persistem.
- Fase impossível de terminar, chefão que não invoca nos limiares, limiar
  pulado, invocado infinito, inimigo preso fora do alcance travando a arena.
- Controle que não responde, direcional sistematicamente errado, botão
  grudado, multitoque cancelando comandos.
- FPS abaixo do piso da §5, engasgo repetido em combate, aquecimento com
  throttle ou aviso térmico.
- Personagem irreconhecível, redesenho livre fora da imagem aprovada, sangue
  acima do grau fechado ou ferida em região errada de forma sistemática.
- Morte por golpe único a partir de HP cheio; combo quebrando por chefão
  intocável além de 1,4 s; janela de combo diferente de 1,6 s.

**Tolerável — pode virar PASSA COM CORREÇÕES, com lista e prazo:**

- Defeito visual menor e localizado (franja de recorte, mancha, um quadro de
  animação), sem afetar leitura nem identidade.
- Texto com erro de digitação, ícone provisório declarado, som faltando num
  golpe específico — desde que listado, não descoberto depois.
- Queda pontual e não repetida de frame fora de combate; carga 1–2 s acima do
  alvo numa fase específica, com causa conhecida.
- Balanceamento fino dentro das bandas (ex.: Guardião em 115–120 s para
  jogador aprendido) com ajuste de HP já calculado para o reteste.

Regra de acúmulo: **três ou mais toleráveis da mesma natureza viram um
bloqueante** (defeito sistêmico, mesmo espírito da revisão de GIFs da ficha
§11). Tolerável sem dono e sem prazo não é tolerável — é bloqueante adiado.

## 8. Roteiro de playtest do autor (sessão guiada de ~30–45 min)

### 8.1 Preparação (antes de o autor pegar o aparelho)

- Builds Android e iOS da mesma versão instaladas e testadas uma vez por quem
  entrega; aparelho carregado, brilho médio, notificações silenciadas.
- Folha de registro aberta (§8.3), cronômetro e, se possível, gravação de tela
  ligada — o veredito se apoia no que aconteceu, não na memória.
- Quem acompanha **não ensina atalho nem joga pelo autor**: só observa, anota
  onde ele travou, errou comando ou fez cara de dúvida, e responde o que o
  jogo deveria ter ensinado.

### 8.2 A sessão, em blocos

| Tempo | Bloco | O que o autor faz | O que observar |
|---|---|---|---|
| 0–5 min | Abertura e menu | Abre o app a frio, mexe nas opções (sangue, botões), entra na fase 1 | Tempo de carga, primeira impressão visual, fidelidade ao traço aprovado, HUD legível no celular |
| 5–15 min | Fases 1–3 | Joga aprendendo: andar, pular, N-N-N, direcionais, esquiva | Ensino funciona sem ajuda externa? Direcionais saem certos? Combo de 10–25 aparece? Sangue lê sem esconder nada? |
| 15–25 min | Fases 5–9 (trechos) | Slots, Ultimate, poção, arena densa, juggle com lançador | Variar golpes é gostoso? Ultimate chega na hora certa? FPS segura na arena cheia? Botões atrapalham a visão? |
| 25–40 min | Fase 10 — Guardião | Luta completa, de preferência duas tentativas (aprender e vencer) | Invocações aos 65%/35% claras? Duração e hits na banda? Marco de 100 alcançável? Morreu por erro dele ou por injustiça do jogo? |
| 40–45 min | Veredito | Autor fala, acompanhante registra | Frase do feel, lista de correções, decisão PASSA / PASSA COM CORREÇÕES / NÃO PASSA |

Se o tempo apertar, cortam-se trechos das fases 5–9 — **nunca** a luta do
Guardião nem o bloco do veredito. Se o autor travar mais de 3 min num trecho
por não entender o que fazer, isso é dado do playtest (ensino falhou ali),
não falha dele: anota-se e destrava-se com a menor ajuda possível.

### 8.3 Como registrar o veredito

Uma página, preenchida na hora e guardada junto das builds testadas:

```
Portão da fatia vertical — Blood Song
Data: ____  Versão/hash: ____  Android (modelo/sistema): ____  iOS (modelo/sistema): ____
Fases 1–10 completadas sem ajuda externa?  sim / não (onde travou: ____)
Guardião: tentativas __  duração da vitória __s  maior combo __  poções usadas __
Invocações 65%/35% aconteceram e foram lidas?  sim / não
FPS/frame time (mediana, 1% low, pior engasgo): ____
Bateria/temperatura em 30 min: ____  Memória pico: ____  Cargas: ____
Bugs bloqueantes encontrados: ____  Toleráveis (com prazo): ____
Frase do autor sobre o feel: "____"
VEREDITO:  PASSA / PASSA COM CORREÇÕES (lista anexa) / NÃO PASSA (motivo: ____)
Assinatura do autor: ____
```

Sem essa folha preenchida, não houve portão — houve só uma jogatina. O
relatório técnico (telemetria de duração, hits, uptime, Ultimates, poções e
dano por fonte, conforme cálculo hits×HP §10) acompanha a folha; divergência
entre telemetria e percepção do autor é registrada, não escondida.

## 9. Pacote de evidências e o que o portão libera

Quem entrega a fatia para o portão apresenta, junto das builds: versão/hash,
modelos de aparelho testados, registro de fps/frame time em arena densa e no
Guardião, telemetria da luta (duração, hits, maior combo, uptime, Ultimates,
poções), lista de bugs conhecidos classificados pela §7 e screenshots em
tamanho real de celular (HUD, acerto S1–S4, Guardião em 100%/64%/34%).
Evidência faltando não reprova sozinha, mas o item correspondente fica
"não verificado" — e item obrigatório não verificado não passa.

**Passando o portão**, libera-se escalar nesta ordem: consolidar números e
pipeline da fatia como molde, produzir os demais estágios/heróis/chefões
sobre o molde e aplicar as faixas do cálculo hits×HP aos 15 chefões restantes.
**Não passando**, corrige-se só dentro da fatia, com reteste conforme §1 —
nenhuma produção nova em escala sobre base reprovada.

---

*Decisão sob delegação do autor em 2026-12-24: fecha o critério mensurável do
portão. O veredito, na hora, é do autor.*
