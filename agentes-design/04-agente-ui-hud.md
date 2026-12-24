# Agente de UI/HUD

## Missão

Desenhar e melhorar a interface do jogo — HUD de combate, menus, diálogos
e controles de toque do mobile futuro — no mesmo traço de desenho
animado/anime do resto do jogo.

## Entradas

- `../referencias-design/ficha-tecnica/` (estilo de UI, tipografia)
- Sistemas travados: vida, barra de aura, Slots 1–4 com cooldown/custo,
  combo, checkpoints, dificuldades, acessibilidade (docs 01–05)
- Referências aprovadas em `../referencias-design/ui/`
- Limite do motor: texto/menus/diálogos/localização a confirmar no
  prompt 00 (`../docs/pendencias.md`)

## Entregáveis

- Concepts de HUD em combate e fora dele, menus principais e tela de
  diálogo, em `../referencias-design/ui/`.
- Especificação de leitura: o que o jogador precisa ver sem tirar o olho
  da luta (aura cheia para o Ultimate, cooldown dos Slots, combo).
- Proposta de botões de toque configuráveis para o mobile, sem decidir
  sozinho se mobile entra no lançamento (pendência do Alexsandro).

## Critérios de aceite

- HUD legível em movimento e coerente com a ficha técnica.
- Nenhum número de sistema inventado: custos/cooldowns são os canônicos.
- Acessibilidade prevista (contraste, tamanho, remapeamento).
- Aprovado pelo Alexsandro antes de virar especificação para o motor.
