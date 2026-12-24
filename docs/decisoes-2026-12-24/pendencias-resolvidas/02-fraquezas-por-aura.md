# 02 — Fraquezas por aura (matriz, multiplicadores, HUD)

> **Decisão sob delegação do autor (2026-12-24 17:44 -03):** “Calcule e resolva as pendências citadas por você.” Valores travados para implementação/playtest; **reversível pelo autor** a qualquer momento. Plataformas finais: **Android + iOS + PC jogáveis** (supera a nota anterior de PC só como bancada). Base numérica: `calculo-hits-hp.md` (DPS de contato 24,8; 2,73 hits contados/s; janela de combo 1,6 s; dano ×1→×3,65; HP 100→260; poção menor 35%).


## Elementos das auras

| Herói | Aura | Elemento |
|---|---|---|
| Alaric von Kreiger | vermelha | sangue vampírico |
| Roderick Arthurion | azul | gelo |
| Morgana Salem | roxa | bruxaria |
| Calenor Silvanthir | verde | natureza viva / luz élfica |
| Borin Stonefist | amarela | terra / forja |

## Multiplicadores (fechados)

| Relação | Lacaios | Chefões |
|---|---:|---:|
| **Fraqueza** (F) | **×1,15** | **×1,075** (metade do efeito: aura densa do chefão) |
| Neutro (–) | ×1,00 | ×1,00 |
| **Resistência** (R) | **×0,90** | **×0,95** |

Aplicam-se a **todo o dano do herói** (básicos, direcionais, Slots, Ultimate), sobre o dano já multiplicado pela progressão. Ponto fraco exposto (×1,5 do cálculo hits×HP) multiplica junto, com teto combinado de **×1,65** em lacaio e **×1,60** em chefão para não furar segmento de luta.

## Matriz herói × tipo de inimigo

Tipos (tag primária única por inimigo): **NP** natureza podre · **AV** areia/vento · **EI** espectral/ilusão · **PM** pedra/metal · **FL** fogo/lava · **VD** vazio/demônio · **LC** luz caída · **SH** sangue/humano corrompido.

| Herói | NP | AV | EI | PM | FL | VD | LC | SH |
|---|---|---|---|---|---|---|---|---|
| Alaric (vermelha) | – | – | R | – | – | R | **F** | **F** |
| Roderick (azul/gelo) | R | **F** | – | R | **F** | – | – | – |
| Morgana (roxa) | – | – | **F** | R | – | **F** | – | R |
| Calenor (verde) | **F** | – | – | – | R | **F** | R | – |
| Borin (amarela) | – | R | **F** | **F** | R | – | – | – |

Leitura de design: cada herói tem exatamente **2 fraquezas e 2 resistências**; o herói que estreia num estágio é forte contra o tipo dominante dele (Roderick×areia no E2, Borin×pedra/espectral no E3, Morgana×vazio no E4, Calenor×vazio/natureza podre no E5, Alaric×sangue/luz caída no fim) — estrear recompensa, sem virar obrigação: neutro sempre fecha a luta no tempo calculado.

## Tags dos 45 lacaios (por estágio)

- **E1 (NP salvo indicação):** Galho-Vivo, Sapo-Gigante Venenoso, Raiz-Subterrânea, Inseto-Carne, Cascudo Apodrecido, Musgo-Corpo, Cobra da Floresta = NP; Névoa-Espectral, Espírito da Árvore Morta = EI.
- **E2:** Ilusão Desfeita, Miragem Falsa = EI; Areia Viva, Vento Cortante, Serpente de Areia = AV; Esqueleto do Deserto, Escorpião Gigante = SH; Estátua Acordada, Guardião das Ruínas = PM.
- **E3:** Cavaleiro de Pedra, Escudeiro de Ferro, Gárgula Viva = PM; Fantasma do Corredor, Sombra do Castelo, Eco do Castelo = EI; Servo Amaldiçoado, Soldado Corrompido = SH; Tocha Viva = FL.
- **E4:** Diabrete de Lava, Criatura de Lava, Esqueleto de Fogo, Rocha Vulcânica Viva, Golem de Cinzas = FL; Demônio Menor, Sussurro do Abismo = VD; Fumaça Tóxica, Véu de Fumaça = EI.
- **E5:** Sombra Primordial, Corrupção Viva, Criatura do Vazio, Demônio Maior, Fragmento do Mal = VD; Espírito Caído, Alma Torturada = LC; Guardião do Núcleo, Criatura da Ruína = PM.

## Tags dos 16 chefões

Guardião da Floresta NP · Corpo Apodrecido do Pântano NP · Senhor da Floresta SH · Demônio da Miragem EI · Serpente do Deserto AV · Sultão das Areias SH · Gárgula Suprema PM · Cavaleiro Amaldiçoado SH · Senhor do Castelo SH · Guardião da Lava FL · Demônio do Abismo VD · Senhor do Submundo VD · Anjo Caído LC · Besta Primordial VD · **Drácula SH (forma 1) → VD (forma 2)** · **Lúcifer LC (forma humana) → VD (forma demônio)**. A troca de tag na forma 2 faz o herói “certo” mudar no meio da luta final (Alaric forte na forma 1 dos dois, Calenor/Morgana na forma 2) — sem trocar de herói no meio: é leitura, não punição, porque neutro/resistente continua dentro da banda abaixo.

## Conta de impacto (não quebra hits×HP)

Tempo de luta escala com 1/multiplicador. Impacto **máximo** possível:

| Caso | Tempo alvo | Com fraqueza (×1,075) | Com resistência (×0,95) | Hits (alvo → fraq. → resist.) |
|---|---:|---:|---:|---:|
| Guardião da Floresta (f.10) | 95 s | 88,4 s (−7,0%) | 100,0 s (+5,3%) | 94 → 87 → 99 |
| Senhor da Floresta (f.30) | 135 s | 125,6 s | 142,1 s | 132 → 123 → 139 |
| Lúcifer (f.151) | 265 s | 246,5 s | 278,9 s | 253 → 235 → 266 |

Tudo dentro da banda de aceite de **±20%** do playtest e menor que a banda de habilidade (±15%) já tolerada pelo HP — **nenhum HP de chefão muda**. Em lacaio: comum de 4 hits vira 3,48 hits efetivos com fraqueza (às vezes mata em 3 — recompensa visível) e 4,44 com resistência (às vezes pede o 5º — nunca vira esponja). É por isso que o multiplicador é 1,15/0,90 e não 1,5/0,5 estilo RPG de turno: aqui ele tempera a escolha de herói sem reescrever os tempos calculados.

## Leitura visual (HUD e dano)

- Número de dano **por swing** (regra já fechada): fraqueza = número **maior + ícone da aura** ao lado e cor da aura do herói; resistência = número **menor e acinzentado**, sem ícone; neutro = branco padrão. Nunca só cor (ícone/tamanho carregam a informação — acessibilidade).
- Na tela de preparação, cada fase mostra os **ícones de tipo** dos inimigos e, ao selecionar herói, setas **▲ fraqueza / ▼ resistência** por tipo presente. No bestiário, a tag de cada inimigo descoberto fica registrada.
- Ao acertar fraqueza pela primeira vez num tipo, toast curto (“Aura verde fere natureza podre”) uma vez por tipo; depois, só o número fala.
- Dados: nova coluna `tag_elemento` em `inimigos.csv`/`chefoes.csv` e tabela `fraquezas_aura.csv` (ver `dados/`); o motor lê multiplicador da tabela, nada hardcoded.
