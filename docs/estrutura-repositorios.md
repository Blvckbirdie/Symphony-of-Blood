# Estrutura dos repositórios — Blood Song

Definido pelo Alexsandro em 2026-12-24: dois repositórios, cada um com um
papel, para o projeto não depender de reler conversas (economia de tokens)
e para design e motor não se misturarem.

## `Blvckbirdie/Symphony-of-Blood` — design (público)

Fonte única do **desenho** do jogo:

- README-mestre, documentos 01–05, história, fichas de personagens,
  decisões travadas e pendências;
- `referencias-design/` — referências visuais e a ficha técnica do
  conceito estético (traços de desenho animado/anime, foco em animação);
- `agentes-design/` — especificações dos agentes de design que os Muses
  executam a partir daqui;
- `analise/` e `andamento/` — análises do que falta e do andamento;
- `dados/` (CSV canônicos), `ferramentas/` (conversor/validador) e
  `prompts/` (os 13 prompts do Antigravity).

## `Blvckbirdie/umbra25d` — motor e jogo jogável (privado)

Fonte única da **construção**:

- Umbra25D Engine v1.1.0 (C++23 + Vulkan 1.3, ECS, física 120 Hz,
  Combat2D/EnemyAI/Camera25D, baker 3D→2.5D, editor, hot-reload);
- é onde o Antigravity desenvolve o jogo jogável, a partir dos prompts e
  especificações vindos do Symphony-of-Blood;
- asset final nasce aqui, a partir da referência aprovada de lá.
  Nada de documento de design mora aqui (a pasta `blood-song/` que chegou
  a ser criada neste repo foi removida por completo em 2026-12-24).

## Como os dois se comunicam

1. Alexsandro dita decisões e a ficha técnica estética.
2. Muses e agentes registram no Symphony-of-Blood: decisões, referências
   aprovadas, dados e prompts detalhados e sem erro.
3. Antigravity lê o prompt da vez e constrói no umbra25d, reportando com
   evidências (build, testes, o que mudou).
4. Muses validam o retorno contra as decisões travadas e o checklist de
   aceite do Symphony-of-Blood; divergência volta como correção, não como
   conversa solta.
5. O que mudar no design é atualizado primeiro no Symphony-of-Blood; o
   motor nunca é a fonte de uma decisão de design, e o design nunca é
   fonte de uma API do motor — API se confirma no código do umbra25d
   (prompt 00).
