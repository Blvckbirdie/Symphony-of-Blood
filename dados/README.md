# Dados canônicos (CSV)

Fonte editável dos números do jogo: heróis, ataques, inimigos, chefões, fases,
ondas e progressão. O JSON de tuning que o motor lê é gerado daqui por
`../ferramentas/csv_para_umbra.py` — nunca edite o JSON gerado à mão.

**Estado (migração issue 4 + cálculo hits × HP da PR 13, 2026-12-24):** IDs e
nomes já no cânone (Alaric/Roderick/Morgana/Calenor/Borin; 45 lacaios; 16
chefões; Guardião 65/35% invocando Galho-Vivo, sem fraqueza a fogo; sem
referências `.tscn`/`res://`). Comportamentos da fatia vertical corrigidos
conforme as fichas (Sapo salta e cospe veneno, Raiz agarra os pés,
Inseto-Carne é enxame, Espírito da Árvore Morta é suporte). Números herdados
dos papéis antigos são ponto de partida de playtest, marcados nas notas — não
cânone de balanceamento. Linha `pendente` só tem identidade (número vazio,
nunca inventado), com uma exceção registrada: HP/limiares dos 16 chefões
(Guardião 850 … Drácula 7.350, Lúcifer 8.400) e HP de Musgo-Corpo (130) e
Cobra da Floresta (40), calculados em hits × HP (PR 13), já entram na linha
`pendente` sem torná-la completa — o pipeline continua pulando a linha até a
ficha existir. `ataques.csv` ganhou `hits_contados`/`hitstop_ms` (multi-tick:
Slot 1 conta 4, Slot 2 conta 2, Ultimate conta 8) e `progressao.csv` trava os
marcos de dano do herói (×1,00→×3,65) e HP (100→260) das fases 10–151, com
poção menor = 35% do HP máximo. Linha `parcial` tem dado utilizável
aguardando validação.
