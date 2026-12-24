# Dados canônicos (CSV)

Fonte editável dos números do jogo: heróis, ataques, inimigos, chefões, fases
e ondas. O JSON de tuning que o motor lê é gerado daqui por
`../ferramentas/csv_para_umbra.py` — nunca edite o JSON gerado à mão.

**Estado (dados além da fatia, proposta local 2026-12-24 sobre a migração issue 4):** 5/5 heróis, 45/45 lacaios, 16/16 chefões e 151/151 fases em estrutura, tudo novo como `parcial`/`PROPOSTA` com `PENDENTE` explícito — ver `../README.md`. Base da migração: IDs e nomes já no
cânone (Alaric/Roderick/Morgana/Calenor/Borin; 45 lacaios; 16 chefões;
Guardião 65/35% invocando Galho-Vivo, sem fraqueza a fogo; sem referências
`.tscn`/`res://`). Comportamentos da fatia vertical corrigidos conforme as
fichas (Sapo salta e cospe veneno, Raiz agarra os pés, Inseto-Carne é
enxame, Espírito da Árvore Morta é suporte). Números herdados dos papéis
antigos são ponto de partida de playtest, marcados nas notas — não cânone
de balanceamento. Linha `pendente` só tem identidade (número vazio, nunca
inventado); linha `parcial` tem dado utilizável aguardando validação.
Detalhes, testes e pendências do autor: `../README.md`.
