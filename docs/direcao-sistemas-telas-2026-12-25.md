# Blood Song — Direção do autor: sistemas e telas (2026-12-25)

> **Data:** 2026-12-25, 17:10 -03 · **Quem decidiu:** o autor, detalhando a
> direção de design a partir das imagens do Shadow Hunter (referências
> oficiais registradas na ficha estética §7.3/§7.4). Este documento registra
> **só o que o autor disse**; o que é estrutura a detalhar depois está marcado
> como **[A DETALHAR]** — nomes, valores e regras finas não são inventados
> aqui. Régua de layout/acabamento da referência, sem copiar arte, ícones ou
> layout-assinatura; desenho próprio gótico à mão, **com o tempero do Demon
> Slayer** em tudo (aura em chamas na cor do herói, cortes em fitas/arcos,
> sangue estilizado localizado, poses dramáticas).

## Nas palavras do autor (resumo fiel)

A primeira imagem é um vídeo; depois *Epic Boss Fights*, mostrando como é o
controle; *character selection* são os bonecos que você pode escolher para
jogar — "na nossa tela de menu de escolha de personagem tem que ser assim
também, tem que seguir essa referência; por isso que eu pedi para fazer
personagens bem característicos". Depois a tela de equipamentos, também
dessa forma: escolher capacete, armadura do tórax, botas, anéis, colares e a
espada; em cima, ouro e matéria-prima para fazer a melhoria dos armamentos e
outro tipo de moeda para comprar artefatos em outra loja, uma loja mística.
Depois batalhas em PvP. Depois a tela de runa/órbita, onde se decide focar
tudo em ataque, tudo em defesa ou tudo em drop de item — escolher entre dano
PvP, dano ao chefão ou ataque básico; defesa/resistência ou outro tipo de
runa de defesa; item drop rate ou sorte. Depois uma tela de luta sem os
controles, que exemplifica a construção do cenário/fundo contextualizado com
a fase: dentro de cada fase cerca de 3 a 4 salas; limpou a primeira sala,
passa para a segunda sem tela de carregamento — a setinha "go", passa para o
lado, outra sala daquela fase. Depois a tela de controle — o modelo do
controle é esse — e a seguinte, lutando contra uma aranha e um arqueiro,
esse é o tipo de controle. "Você vai seguir o design dessas imagens, mas com
o tempero do Demon Slayer."

## O que vira cânone/direção

### 1. Seleção de personagem

- A tela de escolha de personagem segue a referência: lista de retratos,
  herói grande em destaque central, atributos e habilidades ao lado
  (organização da ficha §7.3/§7.4), no traço próprio e sob o critério
  visual §7.1.
- **Personagens bem característicos** é requisito de design do autor —
  silhueta, aura, arma e pose reconhecíveis de imediato na tela de seleção
  (reforça a ficha §2/§8: silhueta reconhecível em tamanho real).
- **[A DETALHAR]** Regras de desbloqueio/entrada dos heróis 2–5 seguem a
  pendência já registrada (fases 31/61/91/121 sob delegação); a tela não
  inventa regra nova.

### 2. Equipamentos — 6 tipos de peça

O herói equipa, por slot:

1. **Capacete**
2. **Armadura do tórax**
3. **Botas**
4. **Anéis**
5. **Colares**
6. **Espada/arma** (a arma de cada herói — espada, machados, chicote, arco,
   machado pesado — conforme a ficha de cada um)

- Tela de equipamentos na forma da referência: personagem cercado pelos
  slots, grade de itens, moedas no topo (ficha §7.3/§7.4), no traço próprio.
- Equipamento tem **melhoria** (upgrade) usando matéria-prima (ver §3).
- **[A DETALHAR]** Atributos por peça, raridades, conjuntos, nível máximo de
  melhoria e impacto nos números hits×HP — estrutura a fechar em design
  antes de qualquer prompt de implementação; nada de número inventado aqui.
  A progressão de dano/HP calculada (×1,00 → ×3,65; HP 100 → 260) continua
  valendo como teto a respeitar quando o mecanismo for detalhado.

### 3. Moedas e lojas

Três recursos, como o autor descreveu na tela de equipamentos:

- **Ouro** — moeda exibida no topo da tela.
- **Matéria-prima** — recurso para fazer a **melhoria dos armamentos**.
- **Moeda da loja mística** — outro tipo de moeda, para comprar **artefatos**
  em outra loja, a **loja mística** (loja separada da comum).

- **[A DETALHAR]** Nomes finais das moedas/matéria-prima, fontes (drop,
  fase, PvP), preços, taxas de melhoria e catálogo de artefatos.
- **Trava que continua valendo:** economia **sem pay-to-win** (decisão sob
  delegação, 2026-12-24). Nenhuma moeda compra poder que quebre a curva
  hits×HP nem o portão da fatia; se um dia houver moeda paga, ela não pode
  virar atalho de força — desenho a fechar com o autor antes de existir.

### 4. PvP

- **Batalhas PvP são modo previsto** do Blood Song (tela de versus/arena na
  régua da referência: retratos em moldura, nível/poder, ranking).
- **[A DETALHAR]** Formato (1×1, arena, ranking/temporada), pareamento,
  balanceamento entre heróis, recompensas e se entra antes ou depois do
  lançamento. PvP não entra na fatia vertical 1–10 nem bloqueia o Marco 0;
  é estrutura de modo a detalhar em marco próprio, pós-portão.

### 5. Runas/órbita — três focos

Sistema de runas (tela de órbita/árvore na régua da referência) em que o
jogador decide onde focar o build. Três focos, nas palavras do autor:

- **Ataque** — escolher entre **dano PvP**, **dano ao chefão** ou **ataque
  básico**.
- **Defesa** — **defesa/resistência** ou outro tipo de runa de defesa.
- **Drop de item** — **item drop rate** ou **sorte**.

- O jogador pode **focar tudo** num dos três (build especializado) — a tela
  comunica o foco e o custo de oportunidade.
- **[A DETALHAR]** Quantidade de pontos/nós, valores por nó, se dá para
  redistribuir (respec) e com que custo, e a interação com equipamentos e
  com a curva hits×HP. Nenhum valor é fechado aqui.

### 6. Fases com 3–4 salas contínuas, sem tela de carregamento

- **Cada fase tem cerca de 3 a 4 salas.** Limpou uma sala, a **setinha
  "go"** indica a passagem; o jogador avança para o lado e entra na próxima
  sala da mesma fase, **sem tela de carregamento**.
- **Cenário/fundo contextualizado com a fase:** a tela de luta sem controles
  da referência é o exemplo de construção de fundo — cada sala é parte do
  mesmo cenário da fase (2 cenários por estágio, variações de iluminação e
  trevas já travadas), com continuidade visual entre salas.
- **Reconciliação com o existente (impacto registrado, sem reescrever o
  fechado):**
  - A fatia vertical 1–10 mantém ordem de ensino, estreias de lacaios,
    encontros e o Guardião na fase 10 como já fechados; o que muda é a
    **estrutura interna de cada fase** — os encontros da fase se distribuem
    pelas 3–4 salas em vez de um corredor único. O detalhamento sala a sala
    da fatia entra no design do Marco 2 (fases 1–9 e fase 10), antes dos
    prompts correspondentes, sem mudar números de HP/dano já calculados.
  - Duração de fase de 3–5 minutos (delegação anterior) continua como
    régua; 3–4 salas é a forma de preencher esse tempo com respiro entre
    encontros.
  - Checkpoint/save e título da fase que aparece e desaparece (ficha §7.2)
    não mudam; a seta "go" é elemento de HUD/mundo no traço do jogo, não
    ícone copiado.
  - **[A DETALHAR]** Regra exata de "sala limpa" (todos os inimigos ×
    objetivo), portas/trancas, retorno a sala anterior, onde o chefão mora
    na fase de chefão e como a câmera/parallax costura as salas no motor —
    fechar no design do Marco 2 e provar na fatia, antes de escalar.

### 6.1 Mecânica de travessia entre salas — vídeo de referência do autor

Em 2026-12-25, 17:18 -03, o autor enviou o vídeo
https://www.youtube.com/watch?v=LJub8o--5as ("Shadow Hunter: Lost World
All Boss (No Death)", compilação de chefões) como **referência oficial de
gameplay e transição**: nas palavras dele, mostra a luta com os chefões,
interessante para entender os **combos** e a **mudança de tela** — na
mudança para a tela do chefão ele está numa tela anterior e, quando passa
para a seguinte, **não há tela de carregamento, ele só atravessa uma
porta**; "isso é interessante incrementar também". Leitura do vídeo e
mecânica que as salas 3–4 ganham:

- **Troca de sala contínua pela borda/limiar arquitetônico** (arcos,
  pilares, vão de porta como moldura visual do cenário): sem tela de
  carregamento e **sem fade**; o jogador cruza o limiar correndo, pulando
  ou com dash e já está na sala seguinte (no vídeo, STAGE 1/2 → 2/2 em
  ~1 s correndo). A **sala adjacente é pré-carregada** antes da travessia
  — o carregamento acontece nos bastidores, nunca na tela do jogador.
- **HUD, cronômetro e momento permanecem** durante a travessia: nada de
  HUD some, o relógio da fase não para e o **momento do salto/dash é
  preservado** ao cruzar o limiar (sem reset de velocidade nem de estado).
- **Indicador "GO" com seta na borda** da tela quando a sala é liberada,
  apontando a passagem (a setinha "go" já travada ganha forma: na borda,
  no traço do jogo, some ao cruzar).
- **Continuidade de arquitetura e paleta** entre salas: a sala seguinte é
  o mesmo lugar continuando (mesmos arcos/pilares/materiais, luz de fundo
  forte e silhueta escura), não um cenário novo desconectado.
- **Entrada na sala do chefão:** ao cruzar o limiar, o **HUD some para
  cinemática curta de apresentação** do chefão (ele surge do lado oposto,
  enorme contra o jogador pequeno) e depois volta, já com a **barra do
  chefão** (inferior central, marcas 65%/35% já travadas). A cinemática
  não é tela de carregamento: é apresentação, curta e sem quebrar o fluxo.
- **Combos como régua de feel:** contador de combo e números de dano
  grandes e legíveis, dash com rastro, ataques no ar e no chão com arcos
  de luz na cor da aura, jogador pequeno contra chefões enormes,
  cenários em silhueta escura com luz forte de fundo — reforça os pilares
  (combos Shadow Hunter, gravidade Symphony of the Night, tempero Demon
  Slayer) sem copiar arte, animação nem layout da referência.
- **Ressalva honesta da porta:** nos trechos vistos **não há porta física
  animada abrindo** — a passagem é limiar/borda arquitetônica; uma porta
  ornamentada aparece ao fundo numa tela de conclusão, sem travessia. No
  Blood Song, a "porta" que o autor pediu entra como **limiar/moldura
  visual desenhada à mão** (arco/vão gótico no traço do jogo) que se
  cruza sem parar; se um dia houver folha de porta que abre, é decisão
  nova do autor, não algo que o vídeo mostre.
- **[A DETALHAR]** Orçamento de pré-carregamento da sala adjacente no
  Umbra25D (memória/atlas), regra de retorno à sala anterior, duração e
  skip da cinemática do chefão e costura de câmera/parallax no limiar —
  fechar no design do Marco 2 e provar na fatia (fases 1–9 e Guardião na
  10), sem mudar números. O Prompt 3.2 entrega a estrutura visual do
  limiar/GO/cinemática e a prova estrutural mínima da travessia
  (determinação do autor, §9); a implementação completa fica aqui.

### 7. Controle — o modelo é o das imagens

- O modelo de controle é o das telas de luta da referência, já registrado
  na ficha §7.2/§7.3/§7.4: joystick/alavanca analógica à esquerda, arco de
  botões à direita com ataque maior, centro livre, combo legível, dano
  flutuante. Nada muda no Prompt 3.2 já entregue; esta direção confirma o
  modelo.

### 8. Tempero Demon Slayer em tudo

- Seleção, equipamentos, runas, loja mística, PvP, cenário e HUD seguem o
  design das imagens de referência **com o tempero do Demon Slayer**: aura
  em chamas na cor do herói, cortes em fitas/arcos de cor intensa, sangue
  estilizado localizado, poses dramáticas, tinta forte sobre o gótico à
  mão — critério visual §7.1 valendo para todas as superfícies, aprovação
  visual do autor por captura.

## Estrutura a detalhar depois (não é cânone fechado)

| Item | O que falta fechar | Quando |
|---|---|---|
| Moedas/matéria-prima | Nomes finais, fontes, preços, taxas | Design de economia, pós-portão |
| Equipamentos | Atributos, raridades, conjuntos, teto de melhoria | Design de sistemas, pós-portão |
| Loja mística | Catálogo de artefatos e regra da moeda | Design de economia, pós-portão |
| PvP | Formato, pareamento, balanceamento, recompensas | Marco próprio, pós-portão |
| Runas/órbita | Pontos, valores, respec, interação com curva | Design de sistemas, pós-portão |
| Salas 3–4 por fase | Sala limpa, retorno, câmera/parallax no limiar, pré-carregamento da sala adjacente, duração/skip da cinemática do chefão (§6.1) | Design do Marco 2, provar na fatia |
| Seleção de personagem | Regra de desbloqueio dos heróis 2–5 | Pendência já registrada |

Nada desta lista bloqueia o Marco 0 (Prompts 3.2/4) nem autoriza
implementação completa: são sistemas de escala, atrás do portão da fatia
vertical. O que o Prompt 3.2 entrega deles é só a estrutura visual e de
dados para aprovação do autor (§9).

## 9. Determinação do autor: o 3.2 é para as seis propostas (2026-12-25, 17:24 -03)

Nas palavras do autor: "3.2 ele tem que ser para as seis novas propostas
que nós colocamos aqui agora." O Prompt 3.2, que era só o passe de arte
do HUD/controles, passa a abranger também as seis propostas desta
sequência de referências: (1) seleção de personagem; (2) equipamentos
em 6 peças; (3) moedas e loja mística; (4) PvP; (5) runas/órbita;
(6) salas contínuas com travessia por limiar/porta, GO e cinemática do
chefão.

Escopo honesto de Marco 0, registrado no prompt revisado: estrutura
visual e de dados das telas/sistemas novos (esquemas versionados,
estados, persistência das escolhas, exemplos marcados [A DETALHAR])
para aprovação do autor por captura, sem implementar economia, PvP ou
sistemas completos nem gameplay fora da fatia; travessia como estrutura
visual do limiar/GO/cinemática mais prova estrutural mínima onde couber,
com a implementação completa (pré-carregamento, câmera/parallax, sala
limpa, retorno, skip da cinemática, salas na fatia) nos Prompts 8/9.
As cinco correções do HUD, o critério visual §7.1–§7.6, as referências
Shadow Hunter com tempero Demon Slayer e o piso de ctest de 10.987
checks continuam valendo.

## 10. Veredito visual do 3.2 e Prompt 3.3 de aproximação (2026-12-25, 18:06 -03)

O autor avaliou as capturas do Prompt 3.2 e reprovou o visual por
distância da referência: o design e a animação têm que ser mais
próximos dos links do Shadow Hunter que ele mostrou (§7.3/§7.4/§7.6 da
ficha estética) — muito distante ainda. Registro normativo na ficha
§7.7. Consequências:

- HUD/controles e as seis telas novas entram em passe de aproximação
  (Prompt 3.3); menus aprovados no 3.1 não se refazem sem ordem nova.
- A estrutura técnica do 3.2 segue válida; PRs #17/#18 do umbra25d não
  mergeiam como arte aprovada e servem de base empilhada do 3.3, com
  piso de ctest de 17.359 checks.
- O 3.3 ataca a distância de forma concreta: personagens grandes e
  característicos com retratos dedicados dos 5 heróis e anel vazado;
  HUD/controles no acabamento da referência; cenário em camadas com
  arco gótico pintado e GO em chamas; animação como critério, provada
  em sequência de capturas ou GIF/vídeo curto.
- Só depois do novo veredito visual do autor as PRs mergeiam como base
  e a sequência segue ao Prompt 4 (spike mobile). Nada aqui fecha
  economia, PvP ou sistemas completos, que seguem pós-portão.

## 11. Observação do autor: visto de forma 3D, nada estático (2026-12-25, 18:08 -03)

Nas palavras do autor: "não tem que estar estático igual está ali no
exemplo que você deu no 3.2, ele tem que ser visto de forma 3D igual no
Shadow Hunter, entendeu? Essa é outra observação também a ser feita.
Você pode alterar o comando para a gente consertar isso lá no
Antigravity, por favor."

Registro normativo na ficha estética §7.8. O Prompt 3.3 foi alterado no
mesmo dia para incluir a apresentação 3D/2.5D como requisito explícito,
sem perder o resto do passe de aproximação:

- Cena vista com profundidade: camadas em parallax real com a câmera se
  movendo (primeiro plano/meio/fundo), chão com perspectiva, luz e
  sombra dando volume, personagens com presença tridimensional na
  leitura (escala, sombra no chão, iluminação) mesmo com arte 2D à mão,
  usando a Camera25D e o pipeline 2.5D do Umbra25D — sem prometer 3D
  poligonal completo se o motor não o entrega neste marco, com a
  fronteira declarada no retorno.
- Seleção/equipamentos/PvP: herói grande com profundidade — fundo em
  camadas, aura e partículas em planos distintos, leve movimento de
  câmera/respiro; nunca boneco colado em painel estático.
- HUD/controles legíveis sobre a cena com profundidade, centro livre.
- Prova em sequências animadas de câmera/parallax, travessia com
  profundidade e cinemática do chefão com escala/profundidade; tabela
  de aproximação com a linha "profundidade/3D".
- Critério §7.1–§7.8, contraste ≥ 4,5:1, piso de 17.359 checks, menus
  aprovados no 3.1 sem regressão; aprovação visual final é do autor.

## 12. Determinação do autor: 3.3 com o design do repositório; personagens só de teste (2026-12-25, 18:58 -03)

O autor determinou mandar agora o comando 3.3 com o design do
repositório Symphony-of-Blood, e que os personagens desse repositório
são só de teste. Registro normativo na ficha estética §7.9. O Prompt
3.3 foi atualizado no mesmo dia:

- Fonte do design é o repositório Blvckbirdie/Symphony-of-Blood —
  ficha estética §7–§7.9, documentos de direção, referências e dados
  registrados; referência externa segue régua, sem copiar arte.
- Personagens atuais são teste/placeholder para provar estrutura,
  presença, animação e profundidade — não são arte final nem cânone
  visual fechado e serão substituídos pela arte aprovada.
- Retratos dedicados são estrutura de teste no traço do repositório,
  um por herói, marcados como teste; o retorno lista cada
  personagem/retrato usado como TESTE substituível.
- Veredito visual do autor é sobre aproximação de design, animação e
  profundidade, não sobre personagem final.
