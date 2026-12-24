# Blood Song — Assets da fatia vertical + manifesto reconciliado

Consolidação autorizada pelo autor em 2026-12-24. Frente: assets da fatia
vertical (fases 1–10, Alaric) e manifesto de animação.
Verificação feita em 2026-12-24 no filesystem local desta conta (Amy).
Nenhuma escrita no GitHub foi feita nesta frente.

## Veredito em uma frase

No papel (manifesto), a fatia está **completa em personagens**: 63 GIFs de
movimento relatados (Alaric 20 + 7 lacaios × 5 + Guardião da Floresta 8).
No disco desta conta, **nenhum binário** desses assets existe: 0 GIFs e
0 PNGs de personagem. Os binários estão só relatados — vivem no pacote
local do lado da M. Os cenários 1–2 do Estágio 1 ainda não têm GIF
(produção pendente, não só transferência). O passo que falta é a
transferência dos binários (detalhe na seção final).

## 1. O que foi conferido, e onde

### Manifesto (texto)
`~/workspace/side-chats/39b0fd59-30ba-4ca7-a29e-e0d194e7a5d8/shared/MANIFESTO.md`
(101 linhas). A seção final, "Contagem atualizada", é a que vale:
**448 GIFs = principais 180/180 + chefes 112/112 + lacaios 156/225**.

Atenção a duas versões defasadas do mesmo manifesto:
- As seções iniciais do próprio arquivo compartilhado estão velhas
  (principais 25/180, chefes 0/112, lacaios 0/225) — foram superadas pela
  "Contagem atualizada" no fim do arquivo. Quem ler só o topo erra a conta.
- A cópia no clone local do Symphony-of-Blood
  (`repos/symphony/referencias-design/animacao/movimentos/MANIFESTO.md`,
  35 linhas) está ainda mais velha (principais 13/180, resto 0). Ela não
  reflete o estado atual e precisa ser substituída pela versão
  compartilhada quando houver escrita no repo.

### Arquivos locais (binários) — contagem real, sem inventar
- `shared/` da conversa com a M: 52 `.md`, 15 `.json`, 5 `.csv`, 2 `.zip`,
  1 `.py`, 1 `.pdf`. **GIF: 0. PNG: 0.**
- Os 2 zips em `shared/` (`blood-song-pacote-m.zip` e
  `blood-song-pacote-m-c7ad4bee.zip`, ~140 KB cada, 144 entradas) são o
  pacote antigo de texto/Godot (`.tres`, `.md`, `.gd`, `.csv`) — nenhum
  GIF/PNG dentro.
- `~/workspace/blood-song/` inteiro (inclui clones `repos/symphony` e
  `repos/umbra`): **GIF: 0**; PNG: 6, todos screenshots de documentação do
  motor Umbra25D (`repos/umbra/docs/images/`), nenhum de personagem.
- Workspace inteiro desta conta: **GIF: 0**. Os PNGs/WebPs existentes são
  do espaço/painel "Blood Song no Antigravity", onboarding e feed — nenhum
  é asset de animação do jogo.
- `referencias-design/` no clone do Symphony: só READMEs e o manifesto
  velho. Os READMEs relatam binários prontos "no pacote local" (69 PNGs em
  `personagens/transparentes/`, `cenarios/cenarios-estagios-1-2.webp`,
  WebPs de UI), mas **nenhum deles está no clone nem em qualquer pasta
  desta conta**.

Conclusão: deste lado só há texto. Todo binário de arte/animação está
relatado, não acessível.

### Fila de continuação
`~/workspace/proactivity/blood-song-continuacao-animacao/fila-continuacao-lacaios.md`
existe e foi conferida. Ela registra o retrato da manhã de 2026-12-24:
440 GIFs, lacaios **148/225**, faltando **77**.

## 2. Reconciliação: manifesto × arquivos × fila

### Os 77 vs 69 restantes — não é divergência, é tempo
- Retrato da fila (manhã): lacaios 148/225 → faltam 77
  (32 do Estágio 4 + 45 do Estágio 5). Conta da fila: Estágios 1–3
  fechados (27 × 5 = 135) + Diabrete de Lava 5 + Rocha-Vulcânica Viva 5 +
  Demônio Menor 3/5 = 148. Confere.
- Retrato do manifesto compartilhado (mais tarde): lacaios 156/225 →
  faltam **69**. O avanço de +8 entre os retratos é exatamente:
  Demônio Menor 3→5 (+2), Fumaça-Tóxica 0→5 (+5), Criatura de Lava 0→1
  (idle, +1). 148 + 8 = 156. Confere.
- Restantes hoje (69): Estágio 4 = 24 (Criatura de Lava faltam 4;
  Esqueleto de Fogo, Sussurro do Abismo, Golem de Cinzas e Véu de Fumaça,
  5 cada = 20) + Estágio 5 = 45 (9 lacaios × 5). 24 + 45 = 69. Confere.
- Conferência interna do manifesto: 31 lacaios marcados 5/5
  (31 × 5 = 155) + Criatura de Lava 1/5 = 156. Chefes: 14 pastas 8/8 =
  112. Principais: 9 × 20 = 180. Total 180 + 112 + 156 = 448. Confere.
- A fila continua válida como ordem de produção; só o ponto de partida
  andou: os itens 1 (Demônio Menor) e 2 (Fumaça-Tóxica) já fecharam e o
  item 3 (Criatura de Lava) está em 1/5. Próximo da fila: Criatura de Lava
  andar/atacar/dano/morte.

### Manifesto × arquivos locais
Divergência total de suporte, nenhuma de contagem: o manifesto descreve
448 GIFs em pastas `principais/`, `chefes/`, `lacaios/`; neste filesystem
essas pastas e arquivos não existem. O próprio manifesto registra o
motivo: "Binários têm bloqueio conhecido no push pelo connector (só
texto); GIFs ficam no pacote local até upload pela web/git do dono."
Ou seja, o estado é conhecido e explicado — não é perda, é transferência
pendente.

## 3. Tabela da fatia vertical (fases 1–10, Alaric)

Regras que valem para todos: traço Demon Slayer (tinta forte, auras em
fitas), fidelidade total à imagem aprovada de referência (sem redesenho
livre), dano localizado onde o golpe acerta, 1 GIF por movimento,
proporção travada entre quadros, folha de 12 quadros com micromovimentos.
GIF é prévia de timing; a folha transparente é a fonte para o Umbra25D.

| Asset da fatia | No manifesto | Movimentos | Binário aqui? |
|---|---:|---|---|
| Alaric (principal) | 20/20 | folha completa de 20 (idle/conversação, andar, correr, pular, double jump, cair, dash, dash aéreo, esquiva, neutros, cima/lançador, frente/investida, baixo/esmagamento, pós-dash, pós-esquiva, aéreo, Slots/Ultimate, dano, morte, respawn, entrada, vitória — conforme folha do manifesto) | Não — só relatado |
| Galho-Vivo | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Sapo-Gigante Venenoso | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Névoa-Espectral | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Raiz-Subterrânea | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Inseto-Carne | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Espírito da Árvore Morta | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Cascudo Apodrecido | 5/5 | idle, andar, atacar, dano, morte | Não — só relatado |
| Guardião da Floresta (chefão) | 8/8 | idle, andar, ataque-raizes, telegrafia, stagger-dano, ataque2, morte, entrada | Não — só relatado |
| Cenário 1 do Estágio 1 (floresta densa) | sem GIF | — | Não; e o GIF ainda não foi produzido |
| Cenário 2 do Estágio 1 (pântano) | sem GIF | — | Não; e o GIF ainda não foi produzido |

Total de personagens da fatia no manifesto: **63 GIFs** (20 + 35 + 8),
todos relatados, nenhum acessível nesta conta.

Notas:
- Os outros 2 lacaios do Estágio 1 (Musgo-Corpo e Cobra da Floresta)
  também constam 5/5 no manifesto, mas não fazem parte da lista da fatia
  desta frente; se a fatia os usar, já estão relatados como prontos.
- Cenários: pelo plano do autor registrado no manifesto, os GIFs de
  cenário vêm **depois** dos GIFs de personagens (10 cenários, textura
  viva ambiente). Existe análise de ambientação pronta
  (`shared/analise-cenarios.md`, proposta de agente: 1A "Floresta dos
  Galhos Mortos", 1B "Pântano da Névoa Baixa" — nomes/paletas são
  proposta, não decisão do autor) e o README de `referencias-design/`
  relata um concept estático `cenarios-estagios-1-2.webp` (4-por-imagem:
  floresta, pântano, deserto, ruínas) pronto no pacote local — também
  inacessível aqui. Para a fatia, cenário é lacuna dupla: falta produzir
  o GIF com textura viva e falta transferir o concept estático.
- Folhas transparentes por movimento (a fonte real para o motor): o
  manifesto não afirma que existam para os 63 movimentos da fatia; ele só
  conta GIFs. Isso precisa ser confirmado com a M na transferência —
  sem folha transparente, o Antigravity tem prévia de timing, não asset
  importável.

## 4. Onde os binários estão

- GIFs de movimento (448 relatados): pacote local do lado da M, nas pastas
  `principais/<personagem>/`, `chefes/<chefão>/`, `lacaios/<lacaio>/`
  descritas no manifesto. Não estão nesta conta, não estão no
  Symphony-of-Blood (clone local sem nenhum binário de arte) e não vieram
  nos zips da conversa compartilhada.
- PNGs transparentes de referência (69 relatados) e WebPs de cenário/UI:
  idem, pacote local do lado da M, com bloqueio de push por connector
  (só texto/UTF-8) registrado nos READMEs.
- Nesta conta: apenas o manifesto em texto, a análise de cenários, a fila
  e os demais documentos de design.

## 5. Caminho para o Antigravity acessar

Destino: repositório **Blvckbirdie/Symphony-of-Blood** (fonte única do
projeto), preservando a estrutura que o manifesto já usa, para a contagem
continuar batendo arquivo a arquivo:

- `referencias-design/animacao/movimentos/principais/alaric/` — 20 GIFs
  (+ folhas transparentes correspondentes, se existirem)
- `referencias-design/animacao/movimentos/lacaios/<slug>/` — 5 GIFs por
  lacaio da fatia (galho-vivo, sapo-gigante-venenoso, nevoa-espectral,
  raiz-subterranea, inseto-carne, espirito-da-arvore-morta,
  cascudo-apodrecido)
- `referencias-design/animacao/movimentos/chefes/guardiao-da-floresta/` —
  8 GIFs
- `referencias-design/animacao/movimentos/MANIFESTO.md` — substituir a
  cópia velha (35 linhas) pela versão compartilhada atual (101 linhas),
  e idealmente podar as seções iniciais defasadas para não induzir erro
- `referencias-design/personagens/transparentes/` — no mínimo os 9 PNGs
  da fatia (Alaric, 7 lacaios, Guardião); ideal os 69 relatados
- `referencias-design/cenarios/` — `cenarios-estagios-1-2.webp` relatado;
  GIFs de cenário 1–2 quando produzidos

Prioridade mínima para destravar a fatia: os **63 GIFs** acima + **9 PNGs**
transparentes + manifesto atualizado. O restante (448 GIFs, 69 PNGs,
WebPs de UI) pode subir em seguida, na mesma estrutura.

Como o connector do GitHub só aceita texto, a subida dos binários precisa
ser pela interface web do GitHub (Add file → Upload files) ou `git push`
local com a credencial do dono — caminho já registrado no README de
`personagens/`. Alternativa equivalente: a M compartilhar os binários na
conversa da conexão, em lotes (começando pela fatia), para esta conta
conferir e organizar antes da subida.

## 6. Passo exato que falta

1. **Transferência dos binários** (único bloqueio dos personagens da
   fatia): M/dono sobe os 63 GIFs + 9 PNGs da fatia ao Symphony-of-Blood
   nas pastas da seção 5, via web ou git local — ou compartilha os lotes
   na conversa da conexão. Sem isso, nem Amy nem o Antigravity conseguem
   ver, revisar incongruência ou importar asset algum; só há o relato.
2. **Confirmação das folhas transparentes** por movimento da fatia: se não
   existirem, produzi-las a partir dos GIFs/referências aprovadas antes do
   prompt de importação no Umbra25D.
3. **Cenários 1–2**: transferir o concept estático relatado e produzir os
   GIFs com textura viva (ordem já fixada: depois dos lacaios; para a
   fatia, antecipar os 2 do Estágio 1 é decisão do autor).
4. **Aceite da transferência**: contar arquivos por pasta contra o
   manifesto (20/5/8), abrir amostra de cada personagem (fidelidade,
   proporção, dano localizado) e registrar tamanhos/hashes no manifesto —
   só então declarar a fatia "assets acessíveis".

## Lacunas e riscos registrados

- 0 binários acessíveis nesta conta; toda a contagem de animação é relato
  do manifesto, ainda não verificável arquivo a arquivo deste lado.
- Manifesto com seções iniciais defasadas e cópia velha no repo: risco de
  leitura errada até a substituição/poda.
- Cenários da fatia sem GIF produzido; nomes 1A/1B ainda são proposta.
- Folhas transparentes por movimento não confirmadas no manifesto.
- Lacaios restantes: 69 GIFs (24 Estágio 4 + 45 Estágio 5), fila válida
  com ponto de partida atualizado na seção 2.
