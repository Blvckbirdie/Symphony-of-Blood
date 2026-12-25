# Validação do Prompt 3.2 — HUD/controles + seis propostas (Marco 0)

**Data:** 2026-12-25 · **Entrega:** PR #18 do `Blvckbirdie/umbra25d`,
branch `feat/marco0-p3-2-hud-and-6-proposals` @ `f5e3dfc`, empilhada
sobre a PR #17 (Prompt 3.1) @ `6f4ae99`. **Especificação:** Prompt 3.2
revisado por determinação do autor (2026-12-25, 17:24 -03), ficha
estética §7–§7.6 e `docs/direcao-sistemas-telas-2026-12-25.md`.

## Veredito separado: técnica × visual

- **TÉCNICA: APROVADA COM RESSALVAS** (abaixo). Diff relatado de
  16 arquivos, +2.453/−22; PR #18 aberta e limpa (`mergeable_state:
  clean` conferido), **não mergeada**.
- **VISUAL: REPROVADO PELO AUTOR (2026-12-25, 18:06 -03)** por
  distância da referência: o design e a animação têm que ser mais
  próximos dos links do Shadow Hunter que ele mostrou — muito distante
  ainda (ficha estética §7.7). Nenhuma tela é arte aprovada; as PRs
  #17/#18 **não mergeiam como arte aprovada** e servem de base
  empilhada para o Prompt 3.3 de aproximação visual/animação.
- **Piso do `ctest`: 17.359 checks, 0 falhas** (15.230 `umbra_tests` +
  2.129 `umbra_descent_tests`), registrado como piso novo **a vigorar
  com o merge das PRs #17 e #18**; na `main` atual o piso mergeado
  continua 10.987. Dos +6.372 sobre 10.987, +2.017 vieram do 3.1
  (PR #17: 13.004) e +4.355 do 3.2 — o relatório soma os dois passes
  sem separar; fica registrado aqui para não inflar o 3.2 sozinho.

## Escopo A — cinco correções do autor

1. **Textura/realismo** — evidência por captura antes/depois; julgamento
   é visual, do autor. Tecnicamente, atlas novo `ui_p32_atlas` com
   gerador versionado.
2. **Centro livre** — PASS no relato/capturas: nenhum ícone de
   habilidade no centro; Slots 1–4 e poção no arco à direita.
3. **Título da fase no centro e desaparece** — PASS: `StageBannerState`
   com fade-out, captura com banner e captura posterior sem ele, sem
   bloquear entrada.
4. **HP realista menor + moldura gótica + perfil escolhível** — PASS
   estrutural, com ressalva: o anel do retrato circular tem miolo opaco
   sobrepondo a imagem do jogador (placeholder declarado nº 1 do
   relatório). A persistência da escolha entrou como chave opcional
   retrocompatível no Save v2. O miolo precisa virar anel vazado antes
   de a tela ser dada como final.
5. **Joystick analógico, zero setas** — PASS: `VirtualJoystick` com zona
   morta, magnitude, clamp ao raio, retorno ao centro e espelhamento,
   testado; capturas em repouso e deslocado.

Refinos das referências (§7.3/§7.4) relatados: combo serifado dourado
sem caixa, fase/cronômetro no topo central, pausa circular superior
direita, barras finas sobre inimigos, barra do chefão inferior central
65%/35%, GO em chamas na borda.

## Escopo B — seis propostas como estrutura, sem cânone inventado

1. **Seleção de personagem** — 5 heróis, destaque central com aura,
   atributos marcados como proposta. Ressalva: retratos de Morgana,
   Calenor e Borin reutilizam Alaric escurecido com cadeado
   (placeholder declarado) — não são os personagens característicos
   finais nem regra de desbloqueio.
2. **Equipamentos 6 peças** — capacete, tórax, botas, anel, colar, arma;
   melhoria por matéria-prima `[A DETALHAR]`, sem efeito em combate.
3. **Moedas e loja mística** — ouro, matéria-prima e moeda mística;
   sem transação real, sem preços de cânone, sem pay-to-win.
4. **PvP** — estrutura visual Alaric × Roderick e ranking de teste; sem
   rede, pareamento ou recompensa.
5. **Runas/órbita** — três focos (ataque/defesa/drop), foco total
   permitido, persistência local, valores `[A DETALHAR]`. Ressalva:
   conectores simples, não linhas desenhadas à mão.
6. **Salas/travessia** — prova estrutural entregue: `StageRoomGraph` +
   `RoomTraversalState`; cruzar o limiar após limpar a sala avança sem
   loading/fade, preserva cronômetro e momento, apaga o GO e oculta o
   HUD na cinemática do chefão (captura com letterbox). Ressalva: o
   limiar visual é coluna geométrica placeholder, não o arco gótico
   pintado. Fronteira honesta: pré-carregamento, costura de
   câmera/parallax, regra de sala limpa integrada, retorno e
   duração/skip da cinemática ficam nos Prompts 8/9, como o prompt
   mandava registrar.

## Restrições técnicas

- **Custo de UI:** 0 B de upload tela cheia/frame mantido; HUD 3.2 com
  220 quads/1.320 vértices, P50 0,0146 ms (−21% vs 3.1), P95 0,0172 ms;
  `legacy_texel_vertices` 0. Sem regressão ao overlay CPU.
- **Contraste:** 11/11 capturas PASS, de 11,08:1 a 14,72:1 (mínimo
  4,5:1), medido e tabelado por tela.
- **Localização:** `strings.csv` com 166 chaves; pseudo-locale capturado
  na seleção de herói sem estouro. Ressalva de evidência: o prompt pedia
  pseudo-locale e ~19,5:9 em todas as telas novas; o relatório traz
  pseudo-locale numa tela e ultrawide no HUD — cobertura parcial,
  a completar no polimento, sem bloquear o aceite técnico.
- **Save v2:** chaves novas opcionais e retrocompatíveis
  (`profile_portrait_id`, `selected_hero_id`, `rune_focus`,
  `selected_rune_node_id`, `equipped_loadout`), migração v1→v2 e CRC32
  preservados e testados.
- **Telas aprovadas:** base é a PR #17 sem refazer menus; nenhum relato
  de regressão nas telas aprovadas. CI não confirmado independentemente
  pelo connector (mesmo limite dos prompts anteriores).

## Placeholders honestos (não são arte aprovada)

Retrato circular com miolo opaco; retratos de Morgana/Calenor/Borin;
limiar como coluna geométrica; conectores de runas simples; nomes/
fontes/preços de moedas, atributos/raridades/teto de melhoria, catálogo
da loja mística, formato do PvP, pontos/valores/respec de runas e
desbloqueios dos heróis 2–5 seguem `[A DETALHAR]`.

## Próximo passo

Veredito visual do autor recebido em 2026-12-25, 18:06 -03:
**reprovado por distância da referência** (design e animação muito
distantes dos links do Shadow Hunter). Próximo passo é o **Prompt
3.3** — passe de aproximação visual e de animação sobre a base
empilhada #17/#18, sem refazer os menus aprovados no 3.1 e sem
regredir esta estrutura técnica, com prova de animação em sequência/
GIF e piso de ctest de 17.359. Só após o novo veredito visual do autor
mergeiam-se PR #17 e depois PR #18, o piso 17.359 passa a vigorar na
`main` e a sequência segue para o Prompt 4 (spike mobile).
