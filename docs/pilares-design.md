# Blood Song — Pilares de Design

**Decisão do autor — 2026-12-24, 20:07 (-03).** Nas palavras dele:

> "a gente tem a gravidade do Symphony of the Night, a gente tem a jogabilidade do Castle Hunter [Shadow Hunter] no sentido de combos de muitas habilidades, de muitas variáveis de golpe, e a gente tem o design interessante como esse jogo do LoL e a série."

Estes três pilares resumem a identidade do jogo. Eles **não substituem** o cânone já travado (151 fases, 5 heróis, 45 lacaios, 16 chefões, Umbra25D, Android/iOS/PC, gótico à mão) — são a régua pela qual qualquer decisão nova de design, arte, animação e implementação é julgada.

## Pilar 1 — Gravidade: Castlevania: Symphony of the Night

- Sensação de movimento no ar: pulo com subida e descida assimétricas, tempo de permanência no ápice, controle aéreo preciso, pouso com peso — nunca flutuação nem deslize.
- É referência de **física e sensação**, não de traço nem de cópia de movimentos.
- Parâmetros de base já registrados: simulação 120 Hz, gravidade assimétrica −36 m/s² (subida) / −52 m/s² (descida), jump cut 0,45, apex hang 0,75, coyote 83 ms, jump buffer 100 ms (a confirmar no código do motor no bootstrap).
- Critério prático: qualquer animação ou código que faça o personagem flutuar, deslizar ou penetrar o chão reprova na revisão de incongruência.

## Pilar 2 — Jogabilidade e combos: Shadow Hunter

- Combos longos com **muitas habilidades e muitas variáveis de golpe**: combate direcional (neutro = sequência de três cortes, cima = lançador, frente = investida, baixo = esmagamento), janela de combo de 1,6 s, 4 slots de especiais (Slots 1–3 customizáveis, Slot 4 Ultimate consumindo a barra de aura), esquiva com slow-mo, poção em ação própria.
- Meta de hits calculada sob delegação: 200–300 hits é teto de luta final (Lúcifer ~253), não meta universal; HP deriva do tempo de luta alvo.
- Movimentos singulares por personagem, sem repetir golpe entre heróis; combos de 200–300 hits sem repetir movimentos nos chefões finais.
- É régua de **fluidez e repertório a ultrapassar**, sem copiar movimentos, desenho ou golpes idênticos.

## Pilar 3 — Design e traço: 2XKO + Arcane, sobre o gótico à mão

- **2XKO** (jogo de luta do League of Legends): leitura de silhueta em luta, impacto, poses-chave, pintura estilizada.
- **Arcane** (série Netflix do League of Legends): pintura à mão sobre 2.5D, textura pictórica, iluminação dramática, personagens expressivos.
- Ambos entram **ao lado** do já estipulado: desenho gótico feito à mão, traço Demon Slayer, dark cartoon/anime, fidelidade total à imagem aprovada, auras vibrantes por herói, dano localizado, sangue estilizado escuro.
- **Alcance total (autor, 2026-12-25):** a amostra de traços vale para **toda superfície visual do jogo**, não só personagens e cenários — menus, HUD, telas de configuração, edição de habilidade/slots, loja, diálogos, morte/vitória e botões de toque. Ordem do autor ao reprovar o menu do Prompt 3: *"ele precisa seguir essa amostra de traços em tudo... Todo tipo de design que envolve o jogo precisa passar por esse critério, ele tem que ser aprovado nesse critério."* Moldura desenhada à mão, textura pictórica visível, definição de contorno e contraste texto/fundo ≥ 4,5:1; proibido painel quadrado chapado sem textura; placeholder técnico não é arte aprovada e a aprovação visual é do autor, por captura. Critérios objetivos na ficha técnica estética §7.1.
- Limite: nada de identidade visual de League of Legends — nenhum personagem, figurino, arma, cenário, símbolo ou paleta-assinatura reconhecível. Se uma arte "parecer LoL", reprova como desvio de identidade. Detalhe na ficha técnica estética, §1.

## Como os pilares se combinam

| Pergunta de design | Pilar que responde |
|---|---|
| Como o personagem se move no ar e pousa? | 1 — Gravidade Symphony of the Night |
| Quantas variáveis de golpe e quão longo é o combo? | 2 — Jogabilidade Shadow Hunter |
| Como o golpe, o personagem e o cenário são desenhados e pintados? | 3 — Traço 2XKO + Arcane sobre gótico à mão |
| Como menu, HUD, configuração, edição de habilidade e loja são desenhados? | 3 — mesma amostra de traços, critério da ficha §7.1 |

Em conflito entre pilares, a ordem é: cânone travado do autor > fidelidade à imagem aprovada > pilares > preferência de quem executa.
