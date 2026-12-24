# Animação de combate — visão

Documento de ligação entre a habilidade, o software e o agente de
animação. Origem: definição do Alexsandro em 2026-12-24.

## A visão, nas palavras dele (resumo)

Um software dentro deste repositório (Symphony-of-Blood) para trabalhar e
melhorar os designs das animações e dos movimentos dos personagens,
buscando **movimentos singulares** — que outros jogos do mesmo modelo não
tenham — e **realismo de dano**: se o boneco é golpeado, mostra o lugar
onde tomou o dano, a ferida, o machucado, o sangue, dependendo da força e
do ângulo do golpe. **Pulos e gravidade semelhantes aos de Castlevania**,
**combos de muitos hits** (200, 300 hits) e **cada personagem com sua
movimentação e seus golpes próprios**: normais, com seta para cima,
depois do dash, depois da esquiva, pulando, etc. Meta declarada:
**ultrapassar a animação de combate do Shadow Hunter: Lost World**.

## Como as peças se ligam

| Peça | Onde vive | Papel |
|---|---|---|
| Habilidade `animacao-combate-blood-song` | custom-skills do Muse | Regras e fluxo de trabalho: singularidade, matriz completa, dano localizado, gravidade Castlevania, combos longos, aceite |
| Software **Animação Lab** | `../animacao-lab/` neste repo | Especificação executável: matriz de golpes validada, modelo de dano localizado, simulador de combo, parâmetros de movimento — com testes |
| Agente de animação | `../agentes-design/02-agente-animacao.md` | Dono da frente no repo: keyframes, timing, estudos de movimento, especificação para o Antigravity |
| Referências e ficha técnica | `../referencias-design/` | Traço desenho animado/anime e a ficha técnica estética do Alexsandro, que norteia tudo |
| Motor / jogo jogável | repositório Blvckbirdie/umbra25d | Onde o Antigravity implementa; base de física/gravidade estilo Castlevania já existe no motor |

Fluxo: Alexsandro dita a direção → agentes propõem movimentos a partir
das fichas e da ficha técnica → o Animação Lab valida singularidade,
completude, dano e combo → Alexsandro aprova → vira especificação/prompt
para o Antigravity → retorno conferido contra o lab.

## Estado atual (2026-12-24)

- Matriz inicial proposta: 5 heróis × 14 contextos = 70 golpes, todos com
  nome e assinatura únicos (validador limpo, 16 testes passando).
- Modelos de dano localizado e de combo longo rodando com exemplos
  numéricos; janela de combo travada de 1,6 s respeitada.
- Tudo que é nome de golpe, variação de movimento e calibragem é
  **proposta** aguardando a ficha técnica estética e a aprovação do
  Alexsandro. Decisões dele ficam registradas em `decisoes.md`.
- Pendências que afetam esta frente: confirmar flipbook 2D e sistema de
  texto/UI no motor (prompt 00), quem opera o Antigravity, e o nível de
  ferida/sangue em tela na ficha técnica.
