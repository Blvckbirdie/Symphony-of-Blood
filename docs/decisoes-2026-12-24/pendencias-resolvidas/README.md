# Blood Song — Pendências resolvidas sob delegação (2026-12-24)

> **Delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.”
> Tudo aqui é **decisão sob delegação, reversível pelo autor**. Plataformas finais:
> **Android + iOS + PC jogáveis**. Base: `../../calculo-hits-hp.md`, cânone em
> `~/memory/topics/blood-song.md`, dados em `../../dados-alem-da-fatia/`.

| # | Documento | Números-chave |
|---|---|---|
| 01 | [Aparelhos de referência](01-aparelhos-referencia.md) | Android piso Galaxy A34 5G 6 GB / referência A54 5G 8 GB + Pixel 7a, Vulkan 1.3, 60 fps 1080p dinâmico (piso 1440×810); iPhone piso 12 (A14) / referência 13 (A15), iOS 17+; PC mínimo GTX 1050 Ti/RX 560 4 GB + 8 GB RAM 1080p60 baixo, recomendado RTX 3060/RX 6600 + 16 GB. Emulador não valida spike/portão |
| 02 | [Fraquezas por aura](02-fraquezas-por-aura.md) | Fraqueza ×1,15 lacaio / ×1,075 chefão; resistência ×0,90 / ×0,95; matriz 5 heróis × 8 tipos (2F+2R cada), tags dos 45 lacaios e 16 chefões; impacto máximo −7,0%/+5,3% no tempo de chefão — nenhum HP muda |
| 03 | [Desbloqueio heróis 2–5](03-desbloqueio-herois.md) | Roderick f.31, Borin f.61, Morgana f.91, Calenor f.121 (após chefão humano do estágio anterior); Slot 1+2+Ultimate na estreia, Slot 3 em +5 fases; catch-up de grupo (HP 113/199/174/195 na estreia); replay com stats limitados à fase |
| 04 | [Progressão/economia](04-progressao-economia.md) | Essência + fragmentos (não gastáveis); ganhos campanha 51.233, comprar tudo + poções 45.082, sobra 12,0% (script validado); sem pay-to-win; replay 25%/10% anti-farm |
| 05 | [Slow-mo/hitstop](05-slow-mo-hitstop.md) | Slow-mo 0,8 s (esquiva perfeita ≤0,12 s) / 1,0 s (quebra de postura), mundo 0,30×, herói 1,0×, cooldown 4 s, timer de combo em tempo real; hitstop 35/60/90/140 ms, timer pausa no hitstop |

## Dados (`dados/`)

- `fraquezas_aura.csv` — matriz completa (40 linhas) para o motor ler.
- `economia.csv` — ganhos/preços por estágio.
- `desbloqueio_herois.csv` — estreia, Slot 3 e catch-up por herói.
- `validar_economia.py` + `validacao-economia.txt` — validação rodada (OK).

## Integração (pronto local, sem PR concorrente)

Estes arquivos são **novos** e não tocam `decisoes.md`, `historia.md` nem o pacote de
prompts. Para integrar ao Symphony-of-Blood: copiar esta pasta para
`docs/decisoes-2026-12-24/pendencias-resolvidas/` em branch própria. Mudanças de esquema
que a implementação pede depois (frente de dados, não esta): coluna `tag_elemento` em
`inimigos.csv`/`chefoes.csv` (tags no doc 02) e leitura de `fraquezas_aura.csv`/
`economia.csv`/`desbloqueio_herois.csv` pelo pipeline CSV→JSON.
