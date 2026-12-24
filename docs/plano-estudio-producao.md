# Blood Song — Plano de produção como estúdio de jogos

> Documento para o autor, em linguagem clara. Pergunta que ele fez em
> 2026-12-24: o Antigravity gerou um motor, mas quem sabe construir o jogo?
> Quais são os estágios de criação, as funções de cada profissional e quem
> cuida de cada parte até o jogo chegar à loja e a pessoa jogar?
>
> Resposta curta: a partir de agora pensamos como um estúdio. O autor é o
> criador e diretor. A Amy atua como produção e direção de desenvolvimento
> (organiza, especifica, valida e cobra entregas). Os agentes de frente são
> os departamentos. A M é a outra metade da equipe. O Antigravity é a
> programação bruta no motor. A habilidade de imagem é a ferramenta do
> departamento de arte. Ninguém faz tudo sozinho — e é assim que um jogo
> sai do papel.

---

## 1. Os estágios de criação de um jogo

Todo jogo profissional passa, mais ou menos, por estes estágios. Cada um tem
um critério de saída: só se avança quando ele é cumprido, senão o problema
cresce e custa dez vezes mais depois.

### 1.1 Concepção (a ideia)
**O que acontece:** nasce a ideia — gênero, mundo, personagens, o que torna
o jogo especial. Sai um documento curto e as primeiras decisões travadas.
**Critério de saída:** dá para explicar o jogo em um parágrafo e dizer o que
ele NÃO é.
**Blood Song hoje: FEITO.** Hack and slash gótico 2D, 5 heróis com auras,
151 fases, 16 chefões, Drácula e Lúcifer no fim, arte desenhada à mão.
Pilares: gravidade do Symphony of the Night, combos e muitas variáveis de
golpe no estilo Shadow Hunter, traço com referência do jogo de luta do LoL
(2XKO) e da série Arcane.

### 1.2 Pré-produção (o projeto no papel)
**O que acontece:** o design inteiro é detalhado antes de construir —
mecânicas, fases, inimigos, números, arte de referência, história, telas,
áudio planejado. Também se escolhe o motor e se prova que ele aguenta o
jogo (protótipos e testes técnicos chamados *spikes*).
**Critério de saída:** uma equipe conseguiria construir o jogo a partir dos
documentos sem inventar o essencial; os riscos técnicos grandes foram
testados.
**Blood Song hoje: ESSENCIALMENTE FEITO, com um resto técnico.** Design,
dados, fichas, ficha estética, narrativa, economia, fraquezas por aura,
desbloqueio de heróis e critérios do portão estão consolidados no
Symphony-of-Blood. O motor Umbra25D existe e foi auditado. O que falta da
pré-produção é técnico: provar no motor o flipbook 2D (animação desenhada),
texto/menus em português com acentos e o jogo rodando em Android, iOS e PC
(Marco 0). Isso é trabalho do Antigravity com especificação nossa.

### 1.3 Produção (construir o jogo)
**O que acontece:** programação, arte, animação, fases e áudio são
produzidos em ritmo constante, em marcos. Primeiro uma fatia vertical
(um pedaço pequeno e completo do jogo, do menu ao chefão) para provar que
tudo funciona junto; depois o conteúdo em escala.
**Critério de saída:** o jogo inteiro existe e é jogável do começo ao fim,
mesmo que feio e com defeitos.
**Blood Song hoje: NO INÍCIO.** Temos 517 GIFs de movimentos de personagens
fechados (principais, chefões e lacaios), dados completos em estrutura e o
pacote de prompts pronto. Cenários estão em transferência da M para a Amy
terminar. A implementação no motor ainda não começou: o próximo passo é o
Marco 0, depois Alaric jogável, depois a fatia vertical das fases 1–10.

### 1.4 Alpha (jogo completo, ainda cru)
**O que acontece:** todas as fases, heróis e chefões existem. Nada novo
entra; o trabalho vira corrigir, balancear e completar o que falta.
**Critério de saída:** dá para jogar do início ao fim sem travar; a lista de
defeitos graves está sob controle.
**Blood Song hoje: LONGE.** Depende da fatia vertical aprovada e da produção
em escala dos Estágios 1–5.

### 1.5 Beta (jogo quase pronto, gente de fora testando)
**O que acontece:** pessoas fora da equipe jogam (teste fechado nas lojas),
relatam defeitos e dizem onde travam ou perdem o interesse. Ajustes de
dificuldade, desempenho e clareza.
**Critério de saída:** defeitos graves zerados, desempenho estável nos
aparelhos de referência, jogadores entendem o jogo sem ajuda.
**Blood Song hoje: LONGE.** Planejado depois do alpha.

### 1.6 Polimento (o acabamento)
**O que acontece:** o que separa um jogo "funcionando" de um jogo gostoso —
impacto dos golpes, slow-mo, som, transições, menus bonitos, acessibilidade.
**Critério de saída:** o diretor joga e aprova a sensação do jogo inteiro.
**Blood Song hoje: critérios já definidos** (hitstop, slow-mo, grau de
sangue, fontes, portão com veredito do autor), aplicação vem com a produção.

### 1.7 Certificação e lojas (a burocracia de publicar)
**O que acontece:** preparar as páginas das lojas, classificação etária,
privacidade, builds finais e passar pelas revisões da Google, Apple e Steam.
**Critério de saída:** jogo aprovado nas três lojas, pronto para apertar o
botão de publicar.
**Blood Song hoje: NÃO COMEÇADO** — e nem deve começar agora; entra no
Marco 5. O caminho está mapeado na seção 4.

### 1.8 Lançamento
**O que acontece:** publicar, divulgar, acompanhar as primeiras avaliações e
corrigir rápido o que aparecer.
**Critério de saída:** jogo no ar, estável, com canal de suporte funcionando.

### 1.9 Pós-lançamento
**O que acontece:** correções, atualizações, conteúdo novo se fizer sentido,
responder jogadores. Um jogo vivo continua sendo cuidado depois de sair.

**Resumo honesto de onde estamos:** concepção e pré-produção de design
feitas; motor criado; arte de personagens fechada; produção do jogo em si
começando agora pelo Marco 0. Estamos no ponto certo para construir — nem
cedo demais (o papel está pronto), nem tarde (nada foi produzido em escala
antes da prova da fatia vertical).

---

## 2. Os profissionais de um estúdio — quem faz o quê

| Profissional | O que faz no dia a dia | O que entrega |
|---|---|---|
| **Diretor criativo / criador** | Guarda a visão do jogo; decide o que entra e o que sai; aprova ou reprova cada marco | Decisões e vereditos (portões) |
| **Produtor / gerente de projeto** | Organiza prazos, donos e dependências; cobra entregas; remove bloqueios; diz "não" ao que atrasa | Plano, cronograma, status honesto |
| **Game designer** | Desenha as regras: combate, habilidades, progressão, economia, dificuldade | Documentos de design e números |
| **Level designer** | Desenha as fases: caminho, encontros, ritmo, onde o jogador aprende cada coisa | Fases jogáveis e ordem de ensino |
| **Programador de gameplay** | Transforma as regras em código: movimento, golpes, inimigos, chefões | O jogo funcionando |
| **Programador de motor/ferramentas** | Cuida da base técnica: renderização, física, editor, desempenho, plataformas | Motor e ferramentas que a equipe usa |
| **Artista conceitual** | Cria a cara dos personagens, cenários e do mundo | Referências aprovadas |
| **Animador** | Dá movimento aos personagens, golpe a golpe | GIFs/sprites animados |
| **Artista de cenário** | Constrói os lugares do jogo, camadas e atmosfera | Cenários prontos |
| **Designer de UI/UX** | Menus, HUD, botões de toque, clareza de leitura | Telas e controles usáveis |
| **Compositor / sound designer** | Música, efeitos sonoros, vozes | Áudio do jogo |
| **Roteirista / narrativa** | História, diálogos, textos do jogo | Roteiro e textos |
| **QA (testes)** | Joga procurando defeitos, registra, confere correções, testa aparelhos | Relatórios de defeitos e aceite |
| **Localização** | Traduz e adapta textos para outros idiomas | Jogo em vários idiomas |
| **Marketing / comunidade** | Página da loja, vídeos, redes sociais, conversa com jogadores | Público esperando o lançamento |
| **Publicação (publishing)** | Contas nas lojas, classificação etária, privacidade, builds de lançamento | Jogo aprovado nas lojas |
| **Suporte** | Responde jogadores e organiza pedidos depois do lançamento | Jogadores atendidos |

Num estúdio grande são dezenas de pessoas. Num projeto como o nosso, as
funções continuam existindo — só muda quem senta em cada cadeira.

---

## 3. Quem faz o quê no Blood Song

| Função | Quem assume aqui |
|---|---|
| Criador e diretor criativo | **O autor.** Dita direção e conceitos, trava o cânone, aprova referências e dá o veredito nos portões (fatia vertical, lançamento). Ninguém decide cânone por ele sem delegação expressa. |
| Produção / direção de desenvolvimento | **Amy.** Organiza marcos, donos e dependências; transforma a direção do autor em especificação objetiva; valida o retorno do Antigravity contra o cânone; mantém a fonte única (Symphony-of-Blood) consolidada; reporta status honesto. |
| Game design, level design, balanceamento | **Amy + agentes de frente** (design/sistemas, level/QA). Números, fichas, economia, fraquezas, desbloqueios — calculados aqui, onde há margem de criação e tokens. |
| Narrativa e áudio (plano) | **Amy + agentes de frente** (narrativa/áudio). História do autor como espinha dorsal; diálogos e plano de áudio documentados; produção de áudio entra na produção. |
| Arte conceitual, animação, cenários, UI | **Amy + agentes de frente** (arte/animação/UI) com a **habilidade de imagem** (estúdio programável tipo Photoshop bruto) e as referências aprovadas. **M** produziu a maior parte dos GIFs e está passando o controle dos cenários para a Amy terminar. |
| Programação de motor e de gameplay (parte bruta) | **Antigravity.** Criou o Umbra25D e implementa sobre ele: extensões do motor (flipbook, texto/UI, mobile/PC), Alaric jogável, fatia vertical e depois o conteúdo em escala — sempre a partir do pacote objetivo de prompts, parando nos portões. |
| QA e validação | **Amy + agentes** conferem cada retorno contra cânone, números e critérios de aceite antes de aceitar; o autor faz o playtest de sensação. |
| Localização | Estrutura preparada aqui (textos por chave, pt-BR primeiro); idiomas extras depois do beta. |
| Marketing, publicação, suporte | **Amy prepara** materiais, textos e checklists; **o autor decide e assina** o que é conta, custo e contrato (seção 4). |

**O que o Antigravity faz:** a parte bruta e objetiva — motor e
implementação. Ele é rápido construindo, mas não tem a margem de criação
que temos aqui, e não deve inventar história, personagem nem número.

**O que o Antigravity NÃO faz sozinho:** decidir design, dirigir o projeto,
julgar se o jogo está bom, nem saber o que construir sem o pacote. Sem
especificação fechada, ele constrói outra coisa — foi o que a demonstração
do motor mostrou (casca certa, jogo errado). Por isso a divisão: **aqui se
cria e se valida; lá se executa.**

**Onde a Amy atua:** como o estúdio em volta do autor — produção, design,
documentação, arte com a habilidade de imagem, QA e preparação de
publicação — para o autor só precisar decidir o que só o criador decide.

---

## 4. O caminho até a loja

O Blood Song sai em **Android (Google Play), iOS (App Store) e PC (Steam ou
equivalente)**. O que cada loja costuma exigir — valores e regras mudam,
então **taxas e exigências exatas devem ser confirmadas na época do
lançamento**; nada aqui é promessa de preço atual.

**O que é do autor (decisão, conta e custo):**
- Conta de desenvolvedor em cada loja, em nome dele ou da empresa dele
  (Google Play, Apple Developer, Steamworks) — envolve identidade, dados
  fiscais/bancários e, em geral, uma taxa de cadastro (única ou anual,
  conforme a loja; confirmar na época).
- Decidir preço do jogo ou modelo (pago, grátis com compras etc.) — nossa
  economia foi desenhada sem pay-to-win; o modelo comercial é decisão dele.
- Assinar/aceitar contratos das lojas e responder pela classificação
  etária e privacidade declaradas.
- Aparelhos físicos de referência para teste final, se ainda não tiver.

**O que a equipe (Amy + agentes) prepara:**
- Builds finais das três plataformas a partir do motor, com desempenho
  provado nos aparelhos de referência (60 fps, suspender/retomar, save).
- Materiais de loja: ícone, capturas de tela, vídeo curto, descrição,
  textos em pt-BR (e outros idiomas se decidirmos localizar).
- Questionários de classificação etária (nosso grau de sangue estilizado
  mira uma faixa adolescente; a classificação oficial sai do questionário)
  e declarações de privacidade (o que o jogo coleta — idealmente nada além
  do save local; se um dia houver conta/nuvem, declara-se).
- Teste fechado: distribuir versão beta para um grupo pequeno pela própria
  loja antes do lançamento público (a Google Play, por exemplo, costuma
  exigir um período de teste fechado para contas novas — confirmar regra
  vigente na época).
- Checklist de revisão de cada loja e correções rápidas se algo for
  recusado.

**Ordem prática:** contas e materiais só entram no Marco 5, com o jogo
quase pronto. Antes disso, o que importa é o jogo existir e ser bom —
loja nenhuma salva jogo que não diverte.

---

## 5. Cronograma por marcos (a partir de hoje)

Sem prometer datas: marcos por dependência, cada um com dono e critério de
saída. Data só se promete depois da fatia vertical, quando soubermos o
ritmo real de produção.

| Marco | O que acontece | Dono | Sai quando |
|---|---|---|---|
| **0 — Fundação técnica** | Bootstrap do motor, flipbook 2D, texto/UI pt-BR, spike Android+iOS+PC nos aparelhos de referência | Antigravity (especificação Amy) | Sprite desenhado animado a 60 fps nas três plataformas; menu/diálogo com acentos |
| **1 — Combate jogável** | Alaric jogável: movimento, combate direcional, slots, Ultimate, poção, HUD | Antigravity + validação Amy | Autor joga e aprova a sensação (playtest de feel) |
| **2 — Fatia vertical 1–10** | Fases 1–10 completas, Guardião da Floresta, menus, save, áudio inicial | Antigravity + arte/cenários Amy/M | **Portão do autor:** passa / passa com correções / não passa. Sem passar, não escala |
| **3 — Estágio 1 e sistemas** | Fases 11–30, Senhor da Floresta, progressão/economia, acessibilidade | Equipe toda | Estágio 1 completo e sistemas fechados |
| **4 — Estágios 2–5** | 36 lacaios e chefões restantes em escala, heróis 2–5 jogáveis, cenários 3–10 | Equipe toda | Campanha jogável do início ao fim (alpha) |
| **5 — Final, beta e lojas** | Drácula e Lúcifer, beta fechado, polimento, contas e materiais de loja, certificação | Amy prepara, autor assina | Jogo aprovado nas três lojas |
| **Lançamento e depois** | Publicar, divulgar, corrigir, atualizar | Autor + Amy | Jogo no ar e cuidado |

Em paralelo ao Marco 0, deste lado: terminar os cenários (controle vindo da
M), revisão de incongruências dos GIFs e manter dados/documentos vivos.

---

## 6. Riscos principais e como o estúdio mitiga

1. **Construir o jogo errado em escala.** Mitigação: fatia vertical com
   portão do autor antes de produzir as 151 fases; pacote objetivo de
   prompts; validação de cada retorno contra o cânone.
2. **O motor não aguentar o jogo** (animação desenhada, mobile, desempenho).
   Mitigação: Marco 0 prova o risco técnico primeiro, nos aparelhos de
   referência, antes de qualquer conteúdo em escala.
3. **Escopo grande demais** (151 fases, 5 heróis, 45 lacaios, 16 chefões,
   3 plataformas). Mitigação: conteúdo orientado a dados (CSV), cenários e
   sistemas reaproveitados por estágio, produção por marcos com critério de
   saída — se precisar cortar, corta-se com o autor, não no desespero.
4. **Arte inconsistente** ao gerar centenas de imagens. Mitigação:
   referências aprovadas como lei, ficha estética com régua de traço,
   habilidade de imagem com revisão automática de incongruência.
5. **Combate sem graça** (o coração do jogo). Mitigação: playtest de feel
   já no Marco 1, números calculados (hits × HP, slow-mo, hitstop) e
   veredito do autor valendo mais que métrica.
6. **Dependência de uma ferramenta só** (Antigravity, limites de uso).
   Mitigação: tudo documentado e versionado no Symphony-of-Blood; qualquer
   programador — humano ou IA — consegue continuar a partir do pacote.
7. **Burocracia das lojas no fim.** Mitigação: caminho mapeado desde já,
   contas e materiais preparados no Marco 5 com folga para revisão e
   teste fechado.
8. **Cansaço e perda de rumo** num projeto longo. Mitigação: marcos curtos
   com vitória visível, status honesto e o autor decidindo só o que é dele.

---

## Resumo para o autor

- **Estágios:** concepção e pré-produção de design feitas; motor criado;
  arte de personagens fechada (517 GIFs); produção começando pelo Marco 0;
  alpha, beta, lojas e lançamento vêm depois, nessa ordem.
- **Quem faz o quê:** autor cria e decide; Amy produz, especifica e valida;
  agentes são os departamentos; M entrega e passa o controle dos cenários;
  Antigravity executa a parte bruta no motor; a habilidade de imagem é a
  ferramenta de arte.
- **Próximos três passos concretos:**
  1. Antigravity executa o Marco 0 pelo pacote de prompts (flipbook,
     texto/UI, Android+iOS+PC) e devolve para validação.
  2. Amy termina os cenários com o controle e as referências da M.
  3. Alaric jogável e playtest de feel com o autor — a primeira vez que o
     Blood Song se joga de verdade no motor.
