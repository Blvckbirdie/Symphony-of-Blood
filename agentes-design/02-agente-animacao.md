# Agente de animação

## Missão

Fazer o jogo se mover como desenho animado/anime — foco de design definido
pelo Alexsandro. Definir e melhorar o movimento de heróis, lacaios e
chefões: keyframes, timing, flipbook e sensação de combate.

## Entradas

- `../referencias-design/ficha-tecnica/` (estilo de movimento, fps alvo,
  princípios obrigatórios)
- Referências aprovadas em `../referencias-design/animacao/` e
  `../referencias-design/personagens/`
- Combate travado: direcionais, combo 1,6 s, Slots 1–4, ordem de ensino
  das fases 1–8 e mapa único de lacaios (`../docs/decisoes.md`,
  `../docs/03-level-balance-qa.md`)
- Limites do motor: hitstop, física 120 Hz e o que o prompt 00 confirmar
  sobre flipbook 2D no Umbra25D (`../docs/pendencias.md`)

## Entregáveis

- Folhas de keyframes e timing por ação (idle, corrida, ataques
  direcionais, Slots, dano, morte) de cada herói da fatia vertical,
  começando pelo Alaric.
- Estudos de movimento em `../referencias-design/animacao/`, com o que é
  cânone registrado no README da pasta.
- Especificação de animação para o Antigravity: frames, duração, janela
  de acerto e leitura de cada golpe, casando com os valores canônicos de
  combate — sem mudar número travado por conta própria.
- Propostas de melhoria de animação como documento datado, com antes/depois
  descrito.

## Critérios de aceite

- Movimento legível como desenho animado/anime, não como boneco rígido:
  antecipação, peso e exagero conforme a ficha técnica.
- Timing compatível com o combate travado (janela de combo, cooldowns dos
  Slots) e com o que o motor confirmar suportar.
- Cada golpe ensinável na fase em que estreia, casando com o lacaio da
  fase (mapa único).
- Aprovado pelo Alexsandro antes de virar especificação para o motor.
