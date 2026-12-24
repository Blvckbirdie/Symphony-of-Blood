# Blood Song — documento de entrega para o Antigravity

Documento autossuficiente, reunido em 2026-12-24 a partir de todo o pacote
do repositório `Blvckbirdie/Symphony-of-Blood` (design, dados e prompts) e
das decisões do Alexsandro até esta data. O Antigravity deve conseguir
trabalhar a partir deste documento sem ler nenhuma conversa.

Regras de leitura:

- **Cânone** é o que está marcado como decisão do Alexsandro ou valor
  travado. Só muda com nova ordem dele.
- **Proposta** está marcada como proposta. Não é cânone até aprovação.
- **Em aberto** está marcado como em aberto. Não decidir pelo Alexsandro;
  implementar de forma que a decisão possa entrar depois sem retrabalho.
- Onde fontes antigas divergirem deste documento, este documento e as
  fichas (`fichas-personagens.md`) vencem. Divergências conhecidas estão
  listadas no fim.

Repositórios:

- `Blvckbirdie/Symphony-of-Blood` (público): design, referências, dados,
  prompts, agentes de design, análise e andamento. Fonte única do projeto.
- `Blvckbirdie/umbra25d` (privado): motor Umbra25D e o jogo jogável. É lá
  que o Antigravity implementa.

Fluxo oficial: Alexsandro dita → Muses/agentes produzem conceitos,
linguagem, pacote e prompts detalhados → Antigravity constrói as partes
efetivas → Muses validam o retorno contra decisões travadas e critérios de
aceite.

---

## 1. Visão e propósito

Blood Song é um **hack and slash 2D gótico**, arte desenhada, para
**PC + mobile**, com 5 heróis jogáveis de auras próprias, combate
direcional com combos longos e 4 Slots de especiais, 151 fases em
5 estágios e 16 chefões.

Propósito declarado pelo Alexsandro: o jogo é ponto de partida e prova de
conceito — criar com IA a engenharia inteira (motor, estrutura, sistemas).
Se a equipe conseguir, o próximo passo é um projeto maior: um app para
colaborar na melhoria da vida da humanidade. Isso é o norte do projeto,
não um requisito de gameplay.

Meta de animação declarada: **ultrapassar a animação de combate do
Shadow Hunter: Lost World**, sem copiar movimentos dele. Movimentos
singulares por personagem, dano localizado realista, gravidade estilo
Castlevania e combos de 200–300 hits (detalhes na seção 6).

Estado em 2026-12-24: o Antigravity está criando o GDD; na sequência,
implementar dados da campanha (151 fases), chefões, combate com 200+
hits e slow-mo, visual dark cartoon rápido, validar e entregar uma
**demo jogável**. Progresso estimado do projeto: ~15% até lançamento
PC+mobile (design ~70%, motor ~85%, código do jogo ~0%, mobile ~0%).

## 2. História

Versão contada pelo Alexsandro em 2026-12-23 (fonte: `historia.md`).

O protagonista é filho de Drácula com uma humana, **Mary** (nome
sugerido por ele). Ao se relacionar com Drácula, Mary aprendeu ciência —
e o povoado a acusava de bruxaria. Drácula já era vampiro, mas ainda sem
poder suficiente para protegê-la.

Sabendo da trama da cidade (padres e até o rei queriam matá-los),
Drácula mandou Mary fugir e encontrá-lo num local combinado. Ela foi
seguida, precisou se distanciar ainda mais e nunca chegou ao ponto de
encontro. Drácula esperou, acreditou que ela morreu. O que ele não
sabia: Mary fugiu grávida. O filho nasceu metade homem, metade vampiro —
e, de alguma forma, mais forte que o pai.

Consumido pelo ódio à humanidade, Drácula buscou poder, tornou-se muito
poderoso, fez daquela cidade um inferno e passou a querer fazer do mundo
inteiro um inferno — sem saber que tinha um filho.

Dezenove anos depois da fuga (a cidade pode se chamar Salem, sugestão do
Alexsandro), Mary morre de uma doença da época. O filho, em outro país,
sem conhecer o pai e tendo dele a imagem de um homem íntegro, parte para
conhecê-lo e aprender ciência. Ao reencontrar um amigo de infância — o
segundo personagem, o dos dois machados —, conhece a verdade.

Os dois recrutam Morgana, de um reino de bruxas, e seguem até a cidade
onde Drácula planeja o ritual para trazer Lúcifer à Terra, para que ele
reine e faça da Terra um inferno. No caminho conhecem a elfa arqueira e
o anão. Juntos, lutam para salvar o mundo.

Mapeamento confirmado pelo Alexsandro em 2026-12-24: **Alaric von
Kreiger é o filho de Drácula e Mary; Roderick Arthurion é o amigo de
infância que conta a verdade.** Nomes provisórios antigos (Libras,
Príncipe, Elfa, Anão Guerreiro) estão supersedidos.

Proposta de fusão narrativa (não canonizada por completo): a história do
Alexsandro como espinha dorsal; a Blood Song, os fragmentos e as cinco
Auras como mecanismo (a canção como selo e chave do ritual; Drácula, ao
buscar poder, quebrou o selo e espalhou os fragmentos); Drácula como
chefão da fase 150, Lúcifer surgindo na 151 quando o ritual se completa
ou é interrompido. As fichas confirmam Drácula 150 / Lúcifer 151; o
significado das auras/fragmentos e o destino de Drácula seguem **em
aberto**.

## 3. Heróis jogáveis

Cinco heróis, cada um com aura, arma, movimentação e golpes próprios.
**Seraphina não entra no elenco** — o quinto herói é Borin Stonefist
(decisão do Alexsandro, 2026-12-24).

| Herói | Origem | Aura | Arma e estilo | Personalidade |
|---|---|---|---|---|
| **Alaric von Kreiger** | Londres, século V d.C. | Vermelha | Filho de Drácula e Mary. **Cabelo branco.** Espada **longa e fina, como a do Alucard** — maior que a das primeiras referências —, golpes precisos, golpe elemental de grande alcance. A espada **cresce até +30% do tamanho inicial** conforme ele fica mais forte, até o fim do jogo | Olhar frio e calmo; carrega um fardo silencioso |
| **Roderick Arthurion** | Reino vasto da Rússia | Azul | **Dois machados pequenos de mão, como o Draven**, ataques rápidos alternando os dois, mais magia. Não nasce com poder de gelo, mas **a magia dele pode chegar a usar poderes de gelo** | Seriedade e raiva contida; herdeiro do trono que perdeu o pai |
| **Morgana Salem** | Salem, continente americano | Roxa densa | Espada, magia e chicote; alterna curto alcance, longo alcance e magia. **Sem chapéu**, cabelo solto | Olhar penetrante e misteriosa; conhece segredos que ninguém mais sabe |
| **Calenor Silvanthir** | **Mundo paralelo**, reino élfico | Verde | **Elfa, mulher.** Espada, arco e flecha e poderes mágicos; mistura corpo a corpo com distância | Serena, mas alerta; vigia tudo ao redor |
| **Borin Stonefist** | Continente proibido, reino dos anões | Amarela | Machado pesado; golpes lentos, força bruta altíssima | Rosto duro e resistente; veterano de muitas batalhas |

Alaric é o protagonista e o herói da fatia vertical (fases 1–10).

## 4. Estrutura da campanha

- **151 fases**: 5 estágios de 30 fases + fase final 151.
- **45 lacaios**: 9 tipos por estágio (supersede o número antigo de 35).
- **16 chefões**: nos estágios 1–4, chefões nas fases x10 e x20 e um
  **chefão humano** na x30; no estágio 5, Anjo Caído (130), Besta
  Primordial (140), **Drácula (150, duas formas: humana e monstruosa)** e
  **Lúcifer (151, duas formas: humana — um homem de cabelo branco — e
  demônio gigante infernal)**.
- **10 cenários**: 2 por estágio. As 150 fases reutilizam esses cenários
  com variações de iluminação e intensidade das trevas. Tema geral:
  gótico sombrio, jornada descendente — cada estágio mais escuro e mais
  infernal até o núcleo do submundo.
- Fases modulares de 3–5 minutos (base de design), com checkpoints,
  dificuldades e acessibilidade previstos nos docs 01–05.

### Estágio 1 — Floresta e Pântano (fases 1–30)

Cenários: floresta densa; pântano. Natureza corrompida, galhos
retorcidos, névoa, musgo escuro.

Lacaios: Galho-Vivo (galhos retorcidos, golpes rápidos de ramo);
Raiz-Subterrânea (surge do solo e agarra os pés); Musgo-Corpo (musgo
escuro, lento e resistente); Névoa-Espectral (quase invisível, ataca de
surpresa); Sapo-Gigante Venenoso (salta e cospe veneno); Inseto-Carne
(enxame que ataca em grupo); Cascudo Apodrecido (casca grossa, golpe de
impacto); Cobra da Floresta (esconde-se entre raízes); Espírito da
Árvore Morta (alma presa numa árvore retorcida).

Chefões: Guardião da Floresta (10, monstro de galhos gigantes); Corpo
Apodrecido do Pântano (20, monstro gelatinoso em decomposição); Senhor
da Floresta (30, humano, comandante das criaturas da floresta).

### Estágio 2 — Miragem e Deserto (fases 31–60)

Cenários: deserto de miragem; ruínas do deserto. Areia viva, ilusões,
estátuas antigas, calor e poeira.

Lacaios: Ilusão-Desfeita (muda de forma para confundir); Areia-Viva
(emerge e puxa para baixo); Esqueleto do Deserto (guerreiro antigo
coberto de areia); Vento-Cortante (ser de poeira, rajadas);
Escorpião-Gigante (cauda venenosa); Estátua Acordada (pedra que se move
lentamente); Miragem-Falsa (cria cópias); Serpente de Areia (move-se sob
o solo); Guardião das Ruínas (protetor antigo corrompido pelo tempo).

Chefões: Demônio da Miragem (40, mestre das ilusões); Serpente do
Deserto (50, cobra colossal); Sultão das Areias (60, humano, comandante
do deserto).

### Estágio 3 — Castelo no Deserto (fases 61–90)

Cenários: exterior e muralhas; interior do castelo. Pedra, gárgulas,
corredores assombrados, tochas amaldiçoadas.

Lacaios: Cavaleiro de Pedra (armadura de pedra, resistente); Fantasma do
Corredor (aparece e desaparece); Servo Amaldiçoado (servo corrompido);
Gárgula Viva (desce das paredes); Sombra do Castelo (cantos escuros);
Soldado Corrompido (guerreiro transformado); Tocha-Viva (fogo
amaldiçoado que se move); Escudeiro de Ferro (escudo enorme); Eco do
Castelo (som que se torna físico).

Chefões: Gárgula Suprema (70, domina as torres); Cavaleiro Amaldiçoado
(80, maldição eterna); Senhor do Castelo (90, humano, comandante do
castelo).

### Estágio 4 — Submundo (fases 91–120)

Cenários: campos de lava; cavernas de cinzas. Magma, fumaça tóxica,
demônios menores, ossos em chamas.

Lacaios: Diabrete de Lava (pequeno e rápido, fogo); Rocha-Vulcânica Viva
(bloco de rocha que se move); Demônio Menor (chifres e garras, agressivo);
Fumaça-Tóxica (nuvem que causa dano ao contato); Criatura de Lava (corpo
de magma); Esqueleto de Fogo (ossos em chamas); Sussurro do Abismo (voz
que ataca a mente); Golem de Cinzas (cinzas vulcânicas); Véu de Fumaça
(esconde-se na fumaça).

Chefões: Guardião da Lava (100, rocha derretida gigante); Demônio do
Abismo (110, demônio poderoso das profundezas); Senhor do Submundo (120,
humano, comandante do submundo).

### Estágio 5 — Núcleo do Submundo (fases 121–150 + 151)

Cenários: núcleo externo; trono ou abismo. Escuridão primordial,
corrupção viva, almas torturadas.

Lacaios: Sombra Primordial (quase sem forma, muito perigosa); Corrupção
Viva (matéria escura que se espalha); Guardião do Núcleo (gigante e
resistente); Espírito Caído (foi nobre, corrompido); Criatura do Vazio
(vem de fora da realidade); Demônio Maior (muito mais forte que os
menores); Fragmento do Mal (pedaço do poder final); Alma Torturada
(espírito preso na escuridão eterna); Criatura da Ruína (destrói tudo ao
redor).

Chefões: Anjo Caído (130); Besta Primordial (140); **Drácula (150, duas
formas)**; **Lúcifer (151, duas formas; forma humana é um homem de
cabelo branco)**.

Nota: os pares de cenários dos estágios 2–5 foram nomeados a partir dos
nomes dos estágios na versão formatada das fichas; só o par do estágio 1
veio do documento original do Alexsandro. Tratar como proposta forte,
confirmável por ele, não como ordem fechada.

Números de vida, dano, velocidade, cooldown e telegrafia **não constam
das fichas** e permanecem pendentes de balanceamento. Os valores nos CSV
e no doc 03 são ponto de partida herdado, não cânone.

## 5. Fatia vertical (primeira entrega jogável)

Antes de produzir o resto, validar o combate: **fases 1–10**, Alaric
jogável, golpes direcionais, combo, Slots 1–4, HUD, controles PC +
touch, lacaios do estágio 1 e o Guardião da Floresta como chefão.
Conteúdo em escala só depois da aceitação da fatia.

Ordem de ensino travada (canônica):

| Fase | Estreia |
|---|---|
| 1 | Galho-Vivo (básico, combo neutro N-N-N) |
| 2 | Sapo-Gigante Venenoso + golpe de investida (frente) |
| 3 | Névoa-Espectral + lançador (cima) |
| 4 | Raiz-Subterrânea + esmagamento (baixo) |
| 5 | Inseto-Carne + Slot 1 |
| 6 | Espírito da Árvore Morta + Slot 2 |
| 7 | Cascudo Apodrecido + Slot 3 |
| 8 | Ultimate (Slot 4) |
| 10 | Guardião da Floresta |

Musgo-Corpo e Cobra da Floresta estreiam nas fases 11–30. Diálogos das
fases 1–10 já estão remapeados para esta ordem no doc 05.

Guardião da Floresta (valores travados): limiares de fase **65% / 35%**
de HP; invocação **só na fase B**, de **Galho-Vivo**, no máximo **2
simultâneos e 4 no total**; sem fraqueza a fogo na fatia vertical; raízes
quebram com golpes pesados/esmagamento.

## 6. Combate e animação

Visão do Alexsandro (2026-12-24): movimentos singulares que outros jogos
do gênero não tenham; realismo de dano localizado; pulos e gravidade de
Castlevania; combos de 200–300 hits; cada personagem com movimentação e
golpes próprios em cada contexto. Software de apoio já criado neste
repositório: **Animação Lab** (`animacao-lab/`), com especificação
executável e 16 testes passando.

### Sistema base (travado)

- Combate direcional: neutro N-N-N, cima = lançador, frente =
  investida/dash-strike, baixo = esmagamento. Contextos adicionais por
  personagem: pós-dash, pós-esquiva/backdash, pulando, caindo.
- **Janela de combo: 1,6 s** (valor canônico reconciliado).
- 4 Slots de especiais customizáveis; Slot 4 = Ultimate, gasta a barra de
  aura. Custos canônicos: Slot 1 = 6 s de cooldown, sem custo; Slot 2 =
  8 s, sem custo; Slot 3 = 10 s + 15 de aura; Ultimate = barra cheia
  (100).
- **Slow-mo** faz parte do combate pedido para a demo (calibragem é
  proposta até playtest).
- Controles: teclado/gamepad no PC, botões touch configuráveis no
  mobile; alvo 60 fps; base responsiva 1920×1080.

### Matriz de golpes singulares (proposta validada)

O Animação Lab traz a matriz inicial: **5 heróis × 14 contextos = 70
golpes** (neutro 1/2/3, cima, frente, baixo, pós-dash, pós-esquiva,
pulando, caindo, Slots 1–4), cada um com nome, descrição e assinatura de
movimento únicos, derivados de arma/aura/estilo das fichas. O validador
reprova contexto vazio, nome repetido e assinatura repetida entre heróis.
Nomes de golpes e assinaturas são **proposta** aguardando aprovação e a
ficha técnica estética; a regra (singularidade + matriz completa) é
decisão do Alexsandro.

### Dano localizado (modelo no Animação Lab)

Dado força, ângulo e ponto de impacto, o modelo calcula: região do
corpo atingida, tipo de ferida pelo ângulo, severidade e sangramento
pela força, marca visual no lugar do dano, hitstop e knockback vetorial.
Exemplo do lab: força 70, ângulo 35°, peito → ferida grave, corte
profundo diagonal, sangramento máximo, hitstop 124 ms. Limiares e
escalas são calibragem proposta; **o nível de ferida/sangue em tela é
decisão do Alexsandro, ainda em aberto**.

### Combos longos

Meta: sustentar **200–300 hits**. O simulador do lab sustenta 300 hits
variando golpes a ~0,30 s, com janela de 1,6 s, decay com piso de 0,45 s
e anti-spam (repetir o mesmo golpe encolhe a janela, variar restaura).
Decay e anti-spam são proposta; a janela de 1,6 s é travada.

### Movimento e gravidade Castlevania

Base já existente no motor Umbra25D (dossiê v1.1.0), a confirmar no
código pelo prompt 00:

| Parâmetro | Valor |
|---|---|
| Simulação | 120 Hz determinística |
| Gravidade de subida | −36 m/s² |
| Gravidade de descida | −52 m/s² (assimétrica, estilo Symphony of the Night) |
| Jump cut | fator 0,45 |
| Apex hang | fator 0,75 |
| Coyote time | 83 ms |
| Jump buffer | 100 ms |
| Hitstop | 100 ms |
| Backdash | com i-frames |

Variação por personagem é **proposta** registrada em
`animacao-lab/dados/movimento.json`: Alaric é a referência equilibrada;
Borin pesado (pula menos, cai mais rápido, quase não recua); Calenor
mais leve e rápida no ar; Morgana flutua e recua mais longe; Roderick
avança agressivo, com pouco recuo.

## 7. Arte

### Traço aprovado

Decisão do Alexsandro em 2026-12-24, a partir de referências que ele
enviou: **traço de Demon Slayer** — tinta forte, contorno confiante,
auras elementais fluindo em fitas, estilo respiração. Antes disso ele
pediu "mais desenho, menos anime" e aprovou o traço Demon Slayer como o
padrão. Direção geral registrada: os traços têm que parecer desenhos
animados/anime, foco em animação, visual dark cartoon rápido.

Correções de personagem já incorporadas: Alaric de cabelo branco e
espada maior (cresce até +30%); Lúcifer homem de cabelo branco; Morgana
sem chapéu; Calenor elfa de mundo paralelo; Borin no lugar de Seraphina.

A **ficha técnica do conceito estético** que o Alexsandro está criando
ainda não chegou; até lá, vale o guia de arte do doc 04 e nenhuma
referência nova vira cânone sem aprovação dele. Modelo de campos em
`referencias-design/ficha-tecnica/MODELO-FICHA-TECNICA.md` — campo vazio
significa não inventar.

### Referências geradas (estado real)

Geradas a partir das fichas, em folhas 4-por-imagem (regra do Alexsandro
para economizar geração), salvas localmente em `referencias-design/`:

- `personagens/`: folhas de referência de todos os personagens — 5
  heróis, 45 lacaios, 16 chefões e formas alternativas de
  Drácula/Lúcifer, no traço aprovado.
- `personagens/transparentes/`: **69 PNGs individuais com fundo
  transparente**, só o personagem, sem ambiente, recortados das folhas
  aprovadas, para uso com o Umbra25D. Recortes problemáticos a revisar:
  `fumaca-toxica`, `lucifer-demonio`, `diabrete-de-lava` e
  `demônio-maior`/`demonio-maior` (pouca transparência, fundo quase todo
  mantido) e resíduos claros de aura no Alaric.
- `cenarios/cenarios-estagios-1-2.webp`: floresta densa, pântano, deserto
  de miragem e ruínas (4-por-imagem, sem personagens). Cenários dos
  estágios 3–5 ainda não gerados.
- Chefões dos estágios 1–2 nas folhas transparentes vieram de folhas
  anteriores ao traço Demon Slayer (única fonte deles até agora) — podem
  precisar de regeneração no traço aprovado.

**Bloqueio de binários no GitHub:** as ferramentas de escrita disponíveis
só aceitam texto UTF-8; PNG/WebP não sobem pelo connector. As imagens
estão prontas no pacote local e os índices em texto já estão no
repositório. Caminho manual: upload pela interface web do GitHub ou
`git push` local com credencial do dono. O Antigravity não deve assumir
que os binários estão no repo remoto até esse upload acontecer.

**Sprites procedurais rejeitados:** o agente do GitHub gerou 68 folhas de
sprites procedurais (512×256, 8 quadros) a partir das fichas. O
Alexsandro viu e rejeitou: "ficou muito ruim, não está com a aparência
de animação que a gente determinou". Não usar como arte final nem como
referência. A issue nº 9 do Symphony-of-Blood instrui refazer seguindo o
design estipulado e as referências aprovadas.

### UI gerada (7 telas)

Layouts gerados no traço aprovado, em `referencias-design/ui/`:

1. Tela inicial (`tela-inicial.webp`)
2. Tela de carregamento (`tela-carregamento.webp`)
3. Configuração de golpes — Slots 1–4 + Ultimate
   (`configuracao-golpes.webp`)
4. Menu de compra/loja
5. Mapas / seleção de fases e estágios
6. Construção de runas
7. Tela de controles (gamepad, teclado e touch)

São layouts de referência, sem texto legível final; texto, menus,
diálogos e localização dependem do sistema de texto do motor (lacuna
abaixo). HUD, menus e fluxo estão especificados nos docs 02/04 e no
prompt 11.

## 8. Motor: Umbra25D

Decisão do Alexsandro em 2026-12-24: **"Blood Song vai rodar no
Umbra25D, reconcilia o pacote para ele"**. Godot 4/GDScript/`.tscn`/
`.tres` estão supersedidos em todo o pacote.

O que o dossiê técnico v1.1.0 (2026-12-23) registra do motor já
existente, no repo privado `Blvckbirdie/umbra25d`:

- Engine própria 2D/2.5D + suíte de ferramentas, C++23 + Vulkan
  1.3/GLSL, CMake/Ninja, **Linux x86_64 e Windows x64** (mobile não
  consta), 121 arquivos / 38.204 linhas, **7.625 checks passando**, CI
  5/5 verde.
- Gameplay 2D com personagens de leitura 3D (2.5D); referências
  Castlevania: Symphony of the Night e a sensação de Shadow Hunter: Lost
  World; Cel-PBR, rim light, iluminação dinâmica 2.5D, parallax gótico,
  fitas de corte HDR, ACES, bloom, partículas.
- Física determinística 120 Hz com os parâmetros da seção 6, rampas até
  50°, plataformas one-way.
- ECS, Combat2D, EnemyAI, Camera25D, Boss, Save com CRC32, scripting
  hot-reload, glTF/GLB com baker 3D→2.5D (`umbra_baker`), Tiled `.tmj`,
  `.uscene`, editor CLI.

### Lacunas a confirmar no repo do motor (prompt 00)

16 itens inventariados em `docs/umbra25d/`, 8 bloqueantes para a fatia
vertical. Principais:

- **Animação 2D flipbook** não citada no dossiê — ameaça direta à arte
  desenhada quadro a quadro.
- **Texto/menus/diálogos/localização** não descritos.
- Sintaxe `.uscene`, schema do TuningHotReloader.
- Extensibilidade do Combat2D para direcionais, Slots, aura e combo.
- Chefão em fases + invocação.
- **Mobile inexistente** no motor: meta PC+mobile mantida, com spike
  Android no Marco 0 (recomendação registrada: preparar já, port
  pós-fatia, Android/Vulkan primeiro).

Nenhuma API foi inventada além do dossiê. O prompt 00
(`prompts/00-bootstrap-inventario-apis.md`) confirma versão, build,
`ctest` ≥ 7.625 e inventaria as APIs reais antes de qualquer código de
jogo. Onde a camada de jogo vive na árvore do Umbra25D é decisão em
aberto.

### Dados

CSV é a fonte editável que gera os dados do motor
(`ferramentas/csv_para_umbra.py`, CSV→JSON testado e idempotente, com
validador). Atenção: os CSV atuais em `dados/` ainda usam IDs antigos
(libras, principe, elfa, anao_guerreiro, lobo_de_raizes etc.), fraqueza a
fogo do Guardião e cenas `.tscn` — tudo supersedido. **Migrar os CSV
para os nomes reais das fichas e fundir os dois dialetos existentes
antes de o jogo consumir os dados.** Nenhum número de balanceamento deve
existir só dentro de um prompt.

## 9. Ordem de execução sugerida

Marcos por dependência (doc 01); conteúdo em escala só após a fatia
vertical aceita:

0. **Fundação** — prompt 00: bootstrap no Umbra25D, confirmar v1.1.0,
   build, `ctest` ≥ 7.625, inventário de APIs (flipbook e texto/UI são
   bloqueantes), branch do jogo, spike Android.
1. **Combate jogável** — Alaric com movimento Castlevania, direcionais,
   combo 1,6 s, Slots, slow-mo, dano localizado; validar contra o
   Animação Lab.
2. **Fatia vertical** — fases 1–10 completas, ordem de ensino, Guardião
   da Floresta, HUD/menus/fluxo, áudio da fatia; playtest do Alexsandro
   do feel de combate. Os prompts 01–12 em `prompts/` detalham esta
   sequência com critérios por prompt.
3. **Estágio 1 completo e sistemas** — fases 11–30, progressão,
   dificuldades, acessibilidade, loja/runas/mapas a partir dos layouts
   de UI.
4. **Estágios 2–5** — 36 fichas de lacaios a criar, chefões 100/110/130/
   140 com ficha nova (mecânica atual incompatível), 80/90/120 em
   revisão; cenários 3–5 a gerar; arte final a partir das referências
   aprovadas.
5. **Fase 151 / Lúcifer** — Drácula 150 e Lúcifer 151 em duas formas.
6. **Lançamento PC + mobile** — builds, testes, loja.

As 8 issues abertas no Symphony-of-Blood espelham os próximos passos
(validação da demo, ficha técnica, inventário flipbook/texto, migração
de CSV, fatia vertical, conteúdo, mobile, decisões narrativas) e a
issue nº 9 trata dos sprites refeitos no design estipulado.

## 10. Critérios de aceite

Checklist completo em `docs/umbra25d/05-checklist-aceite-antigravity.md`
(57 itens). Resumo do que bloqueia entrega:

- Build limpo e `ctest` do motor **≥ 7.625 checks, 0 falhas** — nenhuma
  regressão no Umbra25D.
- Valores canônicos respeitados: combo 1,6 s; Slots 6 s/0, 8 s/0,
  10 s/15, Ultimate 100; Guardião 65/35%, invocação só na fase B,
  Galho-Vivo, ≤2 simultâneos, ≤4 no total; ordem de ensino das fases
  1–8.
- Elenco e estrutura conforme as fichas: 5 heróis (sem Seraphina), 45
  lacaios, 16 chefões, Drácula 150, Lúcifer 151 homem de cabelo branco,
  Alaric de cabelo branco com espada longa/fina crescendo até +30%.
- Combate: direcionais e contextos por personagem funcionando, matriz de
  golpes singular validada no Animação Lab, combos de 200+ hits
  sustentáveis, slow-mo presente, dano localizado visível no ponto do
  golpe, gravidade nos parâmetros da seção 6.
- Arte no traço aprovado (Demon Slayer), a partir das referências; nada
  dos sprites procedurais rejeitados.
- Dados gerados dos CSV migrados, sem números só em prompt; validador do
  pacote limpo.
- Retorno validado pelos Muses contra este documento antes de ser dado
  como pronto; divergência volta para correção, não vira cânone.

## 11. Decisões em aberto (não decidir pelo Alexsandro)

1. Cronologia/geografia: Londres séc. V, Rússia, Salem na América e mundo
   paralelo élfico convivem num mundo próprio ou há explicação de
   tempos/lugares?
2. Roderick perdeu o pai por causa de Drácula? É assim que conhece a
   verdade?
3. Salem da Morgana é o reino das bruxas e a mesma Salem de onde Mary
   fugiu? Mary e Salem são nomes definitivos?
4. Calenor e Borin entram na jornada no caminho ou cada herói vira
   jogável no seu estágio?
5. O que são as cinco Auras e os fragmentos da Blood Song? Por que
   Alaric é mais forte que o pai? Qual o destino de Drácula na fase 150?
6. Ficha técnica estética do Alexsandro (traço, paleta, proporções,
   timing) e nível de ferida/sangue em tela.
7. Mobile no lançamento ou pós-fatia; aparelho de referência.
8. Quem opera o Antigravity, com que acesso ao repo privado do motor, e
   onde a camada de jogo vive na árvore do Umbra25D.
9. Avaliação do protótipo HTML de combate existente (feel) como
   parâmetro oficial.
10. Pares de cenários dos estágios 2–5 (proposta forte, a confirmar) e
    nomes/assinaturas de golpes da matriz (proposta).

## 12. Divergências conhecidas entre fontes

- PDF de design original: 150 fases, 15 chefões, Soberano das Trevas
  final, motor em aberto — supersedido por 151 fases, 16 chefões,
  Lúcifer 151, Umbra25D.
- `dados/*.csv`: IDs antigos, fraqueza a fogo, `.tscn` — migrar antes de
  consumir (seção 8).
- `docs/historia.md`: seção de mapeamento "a confirmar" antiga;
  mapeamento Alaric/Roderick já confirmado, resto em aberto.
- `docs/umbra25d/00–05`: escritos antes das fichas (citam lobos na
  invocação, Libras/Príncipe); valem as fichas, o mapa único de lacaios
  (`06-reconciliacao-fichas.md`) e os docs 01–05 atualizados.
- `docs/agentes-m/`: anterior à decisão Umbra25D, parte mira Godot;
  histórico de processo/QA.
- Cabeçalhos dos docs 01–05 datam fichas e decisão Umbra25D em
  2026-12-23; ambas são de 2026-12-24.

## 13. Índice do pacote

| Onde | O que é |
|---|---|
| `README.md` | README-mestre do repositório |
| `docs/01-coordenacao.md` | Coordenação, marcos, protocolo entre agentes, aceite |
| `docs/02-programacao-umbra25d.md` | Programação no Umbra25D, fatia vertical em tarefas |
| `docs/03-level-balance-qa.md` | Fases 1–10, encontros, balanceamento, playtest |
| `docs/04-arte-animacao-ui.md` | Guia de arte, sprites/animações, UI, pipeline |
| `docs/05-narrativa-audio.md` | Arco narrativo, diálogos 1–10, vozes, áudio |
| `docs/historia.md` | História contada pelo Alexsandro |
| `docs/fichas-personagens.md` | Fichas completas atualizadas (heróis, lacaios, chefões, cenários) |
| `docs/decisoes.md` | Log de decisões travadas |
| `docs/pendencias.md` | Decisões em aberto e divergências |
| `docs/animacao-combate.md` | Visão de animação de combate e ligação das peças |
| `docs/umbra25d/` | Reconciliação para o motor, prompts, pipeline de dados, lacuna mobile, checklist de aceite, reconciliação das fichas |
| `animacao-lab/` | Software de animação: matriz de golpes, dano localizado, combo, movimento, testes |
| `referencias-design/` | Referências aprovadas, transparentes, cenários, UI, ficha técnica |
| `agentes-design/` | Especificações dos 5 agentes de design (concept, animação, cenários, UI/HUD, revisor) |
| `analise/O-QUE-FALTA-PARA-O-ANTIGRAVITY.md` | O que existe, o que falta e ordem de ataque |
| `andamento/` | Análise de andamento do projeto |
| `prompts/` | Regras globais + prompts 00–12 da fatia vertical |
| `dados/` + `ferramentas/` | CSV editáveis, conversor CSV→JSON e validador |

## Adendo (2026-12-24) — histórias, controles, movimentações e double jump

### História e característica de cada herói
- **Alaric von Kreiger** — filho de Drácula e Mary; cabelo branco; espada longa e fina que cresce até +30% conforme ele fica mais forte; aura vermelha; olhar frio e calmo, fardo silencioso; busca o pai acreditando ser um homem honrado e descobre a verdade.
- **Roderick Arthurion** — amigo de infância de Alaric, herdeiro do trono da Rússia que perdeu o pai; dois machados como o Draven; aura azul; magia que pode chegar a poderes de gelo; seriedade e raiva contida; é quem conta a verdade a Alaric.
- **Morgana Salem** — bruxa de Salem, América, de um reino de bruxas; sem chapéu; espada, magia e chicote; aura roxa densa; olhar penetrante, conhece segredos que ninguém mais sabe; recrutada no caminho.
- **Calenor Silvanthir** — elfa (mulher) de um mundo paralelo, reino élfico; espada, arco e magia; aura verde; serena mas alerta.
- **Borin Stonefist** — anão do reino dos anões; machado pesado; aura amarela; golpes lentos de força bruta altíssima; rosto duro de veterano. Seraphina não entra no elenco.

### Enredo
Mary, humana que aprendeu ciência com Drácula, foi acusada de bruxaria; Drácula, já vampiro mas ainda sem poder para protegê-la, mandou-a fugir para um ponto de encontro; perseguida, ela nunca chegou e ele a julgou morta — estava grávida em segredo. O filho, meio homem meio vampiro e mais forte que o pai, foi criado longe; Mary morreu de doença da época 19 anos depois. Por ódio à humanidade, Drácula buscou poder e planeja o ritual para trazer Lúcifer à Terra e transformar o mundo em inferno. Alaric, Roderick, Morgana, Calenor e Borin atravessam os 5 estágios para impedi-lo: Drácula na fase 150, Lúcifer na 151.

### Controles, movimentações e mecânicas
- Controles: teclado/gamepad no PC; botões touch configuráveis no mobile.
- Movimentação singular por personagem; golpes: neutro N-N-N, cima (lançador), frente (investida), baixo (esmagamento), pós-dash, pós-esquiva/backdash com i-frames, pulando e caindo, Slots 1–4 (Ultimate gasta a barra de aura).
- **Double jump (pulo duplo)** faz parte da movimentação, junto de coyote time 83 ms, jump buffer 100 ms, jump cut 0,45 e apex hang 0,75.
- Gravidade Castlevania assimétrica: subida −36 m/s², descida −52 m/s², física determinística 120 Hz, hitstop 100 ms.
- Combos longos de **mais de 200 hits** (meta 200–300), janela de combo 1,6 s, slow-mo, dano localizado por força/ângulo/ponto de impacto com ferida e sangue no local do golpe.

## Movimentações, GIFs e cálculo de variação

Ver `docs/movimentacoes-gifs.md` (folha de 20 movimentos × 5 heróis, GIFs por movimento casados com controles) e `docs/calculo-variacao-golpes.md` (200–300 hits sem repetição: 14 golpes/herói, ~8 continuações por hit, simulador sustentando 300 hits).
