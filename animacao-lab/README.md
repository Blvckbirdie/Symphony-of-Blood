# Animação Lab — software de animação de combate do Blood Song

Software que vive neste repositório (Symphony-of-Blood, o repositório de
design) para trabalhar e melhorar os designs das animações e dos
movimentos dos personagens. Pedido do Alexsandro em 2026-12-24, com a meta
declarada de **ultrapassar a animação de combate do Shadow Hunter: Lost
World**.

O que ele definiu (e este software codifica):

- **Movimentos singulares**: cada personagem tem sua movimentação própria e
  seus golpes próprios — nada de golpe igual entre heróis, nada que outro
  jogo do gênero já tenha igual.
- **Matriz de golpes completa por personagem**: normais (N-N-N), seta para
  cima (lançador), frente (investida), baixo (esmagamento), pós-dash,
  pós-esquiva/backdash, pulando, caindo e Slots 1–4.
- **Dano localizado e realista**: se o boneco é golpeado, mostra o lugar
  onde tomou o dano — ferida/machucado/sangue conforme a **força** e o
  **ângulo** do golpe.
- **Pulos e gravidade estilo Castlevania**: a base já está no Umbra25D
  (gravidade assimétrica de Symphony of the Night, dossiê v1.1.0).
- **Combos de muitos hits**: 200, 300 hits sustentados, sobre a janela de
  combo travada de 1,6 s.

## O que há aqui

```
animacao-lab/
├── README.md                  # esta especificação
├── animacao_lab.py            # protótipo funcional (Python puro, sem dependências)
├── dados/
│   ├── matriz_golpes.json     # 5 heróis × 14 contextos = 70 golpes singulares
│   └── movimento.json         # base Castlevania do motor + variação por personagem
└── testes/
    └── test_animacao_lab.py   # 16 testes (unittest)
```

Status dos dados: **proposta inicial para aprovação do Alexsandro**. Os
nomes/descrições de golpes e as variações de movimento por personagem são
propostas dos agentes a partir das fichas dele (arma, aura, estilo,
personalidade); nada vira cânone sem a aprovação dele e sem a ficha
técnica estética que ele está criando.

## Como rodar

```bash
cd animacao-lab
python3 animacao_lab.py validar
python3 animacao_lab.py dano --forca 70 --angulo 35 --x 0.2 --y 0.72
python3 animacao_lab.py combo --hits 300
python3 animacao_lab.py movimento --heroi borin
python3 -m unittest discover -s testes -v
```

## Os três modelos

### 1. Matriz de golpes + validador de singularidade

`dados/matriz_golpes.json` traz, para cada herói (Alaric, Roderick,
Morgana, Calenor, Borin), um golpe por contexto, com nome, descrição do
movimento e uma **assinatura** (identificador da trajetória/leitura do
golpe). O validador (`validar`) reprova:

- contexto vazio ou desconhecido em qualquer herói;
- nome de golpe repetido entre heróis;
- assinatura de movimento repetida entre heróis — dois golpes com nomes
  diferentes mas a mesma trajetória também são cópia.

É a regra "movimento singular" virando teste automático: quem propor um
golpe novo roda o validador antes de entregar.

### 2. Dano localizado

`dano_localizado(forca, angulo, x, y)`:

- **força** 0–100; **ângulo** em graus (0 = horizontal, 90 = de cima para
  baixo, −90 = de baixo para cima); **(x, y)** ponto de impacto
  normalizado no corpo (x −1..1, y 0 = pés .. 1 = cabeça).
- Devolve região do corpo (cabeça, peito, braço, perna…), tipo de ferida
  pelo ângulo (corte rasante / corte profundo diagonal / impacto
  vertical), severidade e sangramento relativo pela força (com peso extra
  em regiões vitais), marca visual a desenhar, hitstop e vetor de
  knockback seguindo o ângulo.

Exemplo real (força 70, ângulo 35°, peito): ferida grave, corte profundo
diagonal, sangramento 1,0, hitstop 124 ms, knockback (3,44; −2,41) m/s,
reação de lançamento/queda. As escalas (limiares, knockback máximo) são
propostas para calibrar no playtest e com a ficha técnica estética —
inclusive o quanto de sangue/ferida aparece em tela, decisão do
Alexsandro.

### 3. Simulador de combo longo

Sobre a janela travada de **1,6 s** (docs/decisoes.md), o modelo propõe:

- **Decay**: a janela encolhe conforme o combo cresce
  (`1,6 − hits × 0,0035`, piso de 0,45 s) — combo longo exige ritmo cada
  vez mais preciso, sem virar impossível.
- **Anti-spam**: repetir o mesmo golpe em sequência encolhe a janela
  extra (−0,12 s por repetição); **variar os golpes restaura** — é o que
  empurra o jogador a usar a matriz inteira do personagem, que é onde mora
  a singularidade.
- Simulação de exemplo: jogador variando golpes a cada ~0,30 s sustenta
  **300 hits** sem quebrar (janela final de 0,55 s). Com intervalos de
  ~2,0 s o combo quebra cedo, como deve ser.

Decay e anti-spam são propostas; a janela de 1,6 s é travada e não muda
sem decisão do Alexsandro.

### Movimento e gravidade

`dados/movimento.json` registra a base do motor (dossiê Umbra25D v1.1.0,
a confirmar no código pelo prompt 00): simulação 120 Hz, gravidade de
subida −36 m/s² e de descida −52 m/s² (assimétrica, estilo Castlevania:
Symphony of the Night), jump cut 0,45, apex hang 0,75, coyote 83 ms,
jump buffer 100 ms, hitstop 100 ms, backdash com i-frames. Por cima,
variação **proposta** por personagem: Borin pesado (cai mais rápido,
quase não recua), Calenor leve e rápida no ar, Morgana flutua e recua
longe, Roderick avança agressivo, Alaric é a referência equilibrada.

## Como estender

1. Golpe novo ou ajuste: edite `dados/matriz_golpes.json`, rode
   `validar` e os testes. Nome e assinatura precisam ser únicos no jogo
   inteiro.
2. Calibragem de dano/combo: ajuste as constantes em `animacao_lab.py`
   com teste cobrindo a mudança e registre o porquê aqui.
3. Quando o Antigravity implementar no Umbra25D, este lab é a
   especificação executável: matriz, dano localizado e combo viram
   requisitos com exemplo numérico, e o retorno é conferido contra eles.
4. Lacaios e chefões entram na mesma matriz depois (45 lacaios, 16
   chefões das fichas) — mesma regra de singularidade.

## Relação com o resto do projeto

- Skill que governa o trabalho: `animacao-combate-blood-song`
  (custom-skills do Muse).
- Agente dono no repo: `../agentes-design/02-agente-animacao.md`.
- Visão resumida: `../docs/animacao-combate.md`.
- Motor/jogo jogável: repositório Blvckbirdie/umbra25d.
