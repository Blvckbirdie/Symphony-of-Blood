# Blood Song — Retomada 06 · Narrativa e Áudio

**Agente:** Narrativa/Áudio
**Entrega:** propostas para a **issue nº 8** — cada decisão com 2–3 opções, prós, contras e recomendação. **Nada aqui decide pelo autor**; recomendação é só recomendação, e toda opção continua aberta até o Alexsandro escolher.
**Não alterei clones nem GitHub.** Este arquivo é só proposta, para virar comentário/registro da issue 8 depois da escolha do autor.

## Fontes lidas

- `shared/historia-blood-song.md` — história contada pelo Alexsandro (2026-12-23): Alaric filho de Drácula e Mary, fuga de Salem, morte de Mary 19 anos depois, reencontro com Roderick, recrutamento de Morgana, encontro com Calenor e Borin, ritual para trazer Lúcifer.
- `shared/fichas-personagens-alexsandro.md` e `repos/symphony/docs/fichas-personagens.md` (2026-12-24) — heróis, origens, auras, 45 lacaios, 16 chefões, Drácula 150 e Lúcifer 151 em duas formas.
- `shared/07-narrativa-audio-localizacao.md` — glossário, chaves de localização, diálogos 1–10 remapeados, 107 assets de áudio da fatia vertical, pendências P-01 a P-12.
- `repos/symphony/docs/historia.md`, `decisoes.md`, `pendencias.md`, `05-narrativa-audio.md` e `agentes-m/04-reconciliacao-narrativa.md`.

## O que já está travado (não é proposta, é base)

Para não reabrir o que o autor já decidiu:

- **Alaric von Kreiger é o filho de Drácula e Mary; Roderick Arthurion é o amigo de infância dos dois machados que conta a verdade** (`decisoes.md`, 2026-12-24). Libras/Príncipe/Elfa/Anão Guerreiro estão supersedidos.
- **Calenor Silvanthir é elfa, mulher, de mundo paralelo/reino élfico** (fichas, 2026-12-24). Seraphina não entra. A proposta 4 abaixo, portanto, **não** reabre gênero/espécie — trata do papel narrativo dela.
- **Drácula é o chefão da fase 150 (humana → monstruosa) e Lúcifer o da 151 (humana → demônio gigante)**. O “Soberano das Trevas” do documento 05 foi substituído por Drácula; o que falta é o mecanismo (auras/fragmentos/selo) e o destino dele.
- 5 heróis com auras (vermelha, azul, roxa densa, verde, amarela), 151 fases, 5 estágios, 45 lacaios, 16 chefões, fatia vertical fases 1–10 com Alaric, motor **Umbra25D v1.1.0** (Godot supersedido — isso afeta localização/áudio, ver §9).
- **Fusão proposta, ainda não formalizada:** história do autor como espinha dorsal; Blood Song/fragmentos/auras como mecanismo do selo/ritual. As propostas 1 e 2 são justamente a formalização que falta (`pendencias.md` itens 6–7).

**Como ler:** cada proposta traz *a pergunta*, as opções com prós/contras, uma *recomendação* e *o que ela destrava/bloqueia* (quais documentos/artefatos mudam conforme a escolha).

---

## Proposta 1 — O que são as auras, os fragmentos e o selo?

**Pergunta:** na história do autor não há canção nem fragmentos; no documento 05 eles são o centro. Como os dois se ligam sem virar duas mitologias paralelas?

### Opção 1A — Fragmentos são as chaves do ritual; auras são as vozes que selam (fusão completa)
A Blood Song selava o Abismo/Lúcifer. Drácula, buscando poder para vingar Mary, quebrou/roubou o selo e espalhou (ou os comandantes guardam) cinco fragmentos, um por estágio, cada um corrompendo a terra. O ritual dele precisa dos fragmentos reunidos **e** das cinco auras juntas para abrir a porta por dentro. Os heróis recolhem os fragmentos para impedir o ritual e descobrem tarde que reunir era parte do que o ritual exigia; a saída é cantar a Blood Song **sem a sexta voz** (Lúcifer) na 151. Aura = nota de sangue de cada herói; é sistema de gameplay e identidade visual ao mesmo tempo.
- **Prós:** preserva quase tudo do 05 (arcos por estágio, comandantes trágicos, Lúcifer oculto até a 151, tema musical que se completa, diálogos 1–10 com menções a fragmento/cançao); dá função narrativa a aura/barra/Ultimate; o título do jogo continua significando algo dentro da história; Drácula ganha causalidade (ele quebrou o selo por ódio) sem apagar o ritual.
- **Contras:** é a opção mais “explicada” — exige uma cena/texto que amarre Mary, ciência e canção (ex.: a ciência que Mary aprendeu era, em parte, o conhecimento da Blood Song); risco de o jogador sentir que foi enganado ao reunir os fragmentos se a virada não for plantada cedo.
- **Destrava:** abertura, diálogos 5/8/9/10 ficam válidos com ajustes pontuais; identidade musical “tema que se completa + sexta voz” permanece.

### Opção 1B — Auras são herança de sangue/poder; fragmentos são pedaços do poder de Drácula (sem canção literal)
Não há canção-selo antiga. “Blood Song” é o nome do ritual de Drácula (ou do poder que ele acumulou). Os fragmentos são pedaços desse poder plantados nos cinco estágios (cada comandante humano recebeu um e corrompeu sua terra). Aura é a manifestação do poder de cada herói: sangue vampírico em Alaric, magia de gelo em Roderick, bruxaria em Morgana etc. Reunir/destruir os fragmentos enfraquece o ritual.
- **Prós:** mais perto da história contada pelo autor, sem mitologia cósmica prévia; cada aura ganha justificativa própria e ligada à origem do herói; comandantes viram tenentes de Drácula, o que reforça a vingança como motor.
- **Contras:** perde o desfecho “vencer cantando sem a sexta voz” e boa parte da identidade musical já desenhada; título vira metáfora e precisa de explicação nova; diálogos que falam de “nota/cançao/fragmento” (fases 3, 5, 8, 10) precisam de reescrita maior; Lúcifer entra só pelo ritual, sem a regra da ausência/nota errada.
- **Destrava:** fichas de aura por herói; **bloqueia/reabre:** tema de Lúcifer, abertura do 05, glossário de canção/selo.

### Opção 1C — Híbrido enxuto: selo existe, fragmentos são âncoras, auras não são “notas”
Existe um selo antigo sobre o lugar do ritual (a cidade/Salem e o submundo sob ela), sustentado por cinco âncoras/fragmentos. Drácula corrompeu as âncoras para transformá-las em chaves do ritual. As auras não são vozes da canção: são o sinal de que cada herói consegue tocar uma âncora sem ser corrompido (sangue, magia, origem). “Blood Song” é o nome que o povo deu ao som que as âncoras fazem quando uma é tocada/libertada.
- **Prós:** mantém fragmentos por estágio e o objetivo de jornada; menos lore para explicar que a 1A; aura continua visual/sistema sem precisar de linhagem de cantores; funciona bem se o autor quiser tom mais de tragédia familiar e menos de melancolia cósmica.
- **Contras:** enfraquece o clímax musical (sexta voz vira efeito, não personagem); o “por que cinco heróis?” fica mais fraco que na 1A (qualquer pessoa forte poderia tocar âncora?); exige definir quem fez o selo e por quê — pergunta nova.
- **Destrava:** estrutura de estágios igual; **reabre:** desfecho da 151 e temas musicais dos estágios 5/Lúcifer.

**Recomendação: 1A.** É a fusão já proposta, aproveita o material existente (05 + 07) com ajuste cirúrgico em vez de reescrita, e resolve de uma vez aura como gameplay, fragmento como objetivo de estágio e Lúcifer oculto. A condição é plantar cedo (abertura + fase 5) que reunir fragmentos é perigoso, para a virada da 151 ser justa.

---

## Proposta 2 — Qual é o destino de Drácula na fase 150?

**Pergunta:** Drácula não sabe que tem um filho. Na 150, pai e filho se enfrentam em duas formas (humana → monstruosa). O que acontece com ele — e isso muda o sentido da 151?

### Opção 2A — Redenção parcial e sacrifício contra Lúcifer
Ao descobrir (na luta ou entre as formas) que Mary viveu, fugiu grávida e que Alaric é o filho, Drácula hesita. A forma monstruosa é o ódio/poder tentando continuar; derrotado, ele usa o resto do poder para segurar a porta/ritual e dar aos heróis a chance de cantar na 151 — morre (ou se desfaz) salvando o filho que não conheceu.
- **Prós:** fecha o arco trágico com emoção; a revelação da gravidez secreta paga na cena mais importante; Alaric não precisa matar o pai a sangue-frio, o que combina com “buscava um homem íntegro”; dá função dramática às duas formas (homem × monstro que o ódio fez).
- **Contras:** exige escrita e encenação cuidadosas para não parecer perdão fácil de quem fez da cidade um inferno; se o autor quer Drácula vilão até o fim, esta opção suaviza demais; precisa decidir se ele sabe antes da 150 ou só nela.
- **Destrava:** cena entre 150 e 151, tema musical de Drácula (humano trágico → monstruoso → sacrifício), desfecho na cidade.

### Opção 2B — Morte sem redenção; o ódio consumiu o homem
Drácula descobre o filho e mesmo assim escolhe o ritual/poder (ou nem acredita). Alaric o derrota nas duas formas e ele morre como o monstro em que se tornou. O ritual, já em curso, traz Lúcifer para a 151 mesmo sem ele.
- **Prós:** vilão consistente; peso para Alaric (matar o pai que idealizava); simples de encenar e de entender; não compete com Lúcifer como ameaça final.
- **Contras:** desperdiça parte da tragédia (Mary/fuga viram só pano de fundo); risco de o jogador achar o confronto frio depois de 150 fases de construção; a revelação do filho perde impacto se nada muda nele.
- **Destrava:** desfecho mais sombrio; **reabre:** tom do final e se Alaric herda algo do pai (poder, título, maldição).

### Opção 2C — Sobrevive derrotado/exilado; destino aberto para continuação
Derrotado e sabendo do filho, Drácula não morre: perde o poder/forma monstruosa, é exilado, preso pelo selo refeito ou some. Os heróis enfrentam Lúcifer na 151 sem ele. O final deixa a relação pai-filho em aberto.
- **Prós:** preserva personagem forte para DLC/continuação; evita tanto o perdão fácil (2A) quanto a frieza (2B); combina com “selo refeito como coro, não prisão” do 05, se ele ficar do lado de dentro/fora.
- **Contras:** pode parecer fuga da decisão (“não morreu nem se redimiu”); exige definir onde ele fica e por que não ajuda/atrapalha na 151; final menos fechado para um jogo de 151 fases.
- **Destrava:** gancho de continuação; **bloqueia:** texto final e créditos até definir o paradeiro dele.

**Recomendação: 2A**, com a descoberta acontecendo **entre as duas formas** (a forma humana ouve a verdade; a monstruosa é a recusa/ódio; a derrota devolve o homem por um instante para o sacrifício). Se o autor preferir vilão absoluto, 2B é a alternativa limpa — mas aí vale reforçar, nos estágios 4–5, que o homem já não está lá.

---

## Proposta 3 — Cronologia e origens: como esses cinco se encontram?

**Pergunta:** as fichas dão origens que não convivem numa cronologia real simples — Alaric, Londres, século V; Roderick, reino vasto da Rússia, herdeiro que perdeu o pai; Morgana, Salem, continente americano; Calenor, mundo paralelo/reino élfico; Borin, continente proibido/reino dos anões. E a história diz: Alaric em “outro país”, reencontra o amigo de infância, recrutam Morgana no reino de bruxas, conhecem elfa e anão no caminho. Como amarrar?

### Opção 3A — Mundo próprio de fantasia, sem cronologia real (origens são lugares, não datas)
Londres/Rússia/Salem são nomes de lugares deste mundo gótico, não da Terra histórica. “Século V” vira era antiga do mundo (ou sai da ficha e vira “Londres, a cidade velha”). Todos vivem na mesma época; a jornada é geográfica: Alaric parte de onde Mary o criou, reencontra Roderick, vão ao reino de bruxas de Morgana (Salem), depois atravessam floresta/deserto/castelo/submundo até a cidade do ritual, encontrando Calenor e Borin no caminho.
- **Prós:** zero fricção para o jogador; fichas quase não mudam (só o “século V” precisa de leitura); mapa de estágios = rota da jornada; amigo de infância faz sentido (cresceram perto, Roderick depois voltou ao reino dele / perdeu o pai).
- **Contras:** perde o charme de “tempos diferentes”; precisa explicar por que um herdeiro da Rússia é amigo de infância de um rapaz criado escondido — exige um parágrafo de passado comum.
- **Destrava:** mapa-múndi simples, ordem de entrada (proposta 5), glossário de lugares.

### Opção 3B — Tempos/lugares diferentes reunidos pelo selo/ritual
As origens são literais e desencontradas de propósito: Alaric vem de uma Londres antiga, Morgana de uma Salem de outro continente/época, Calenor de mundo paralelo, Borin de continente proibido. O que os reúne é a quebra do selo: fragmentos/auras chamam cada herói através de distância (e talvez tempo), e a jornada acontece num lugar “entre” — os cinco estágios não são um país, são a descida até o ritual.
- **Prós:** transforma a divergência em conceito; justifica Calenor (mundo paralelo) e auras como chamado; cada estágio pode ter cara de época/lugar diferente sem estranheza; amigo de infância vira exceção a explicar (Roderick conheceu Alaric porque o chamado já os ligava desde crianças?).
- **Contras:** lore mais pesada e mais perguntas (por que só eles? quem chamou?); risco de confundir a história familiar simples do autor; exige decidir se há viagem no tempo ou só distância.
- **Destrava:** direção de arte por estágio mais livre; **reabre:** abertura e explicação das auras (liga com a proposta 1).

### Opção 3C — Mesma época, mundo grande: a jornada é longa e os estágios são regiões
Tudo é contemporâneo, mas o mundo é vasto e dividido: Londres (onde Alaric nasceu/foi criado), Rússia (reino de Roderick, em crise pela morte do pai), Salem no continente americano (reino de bruxas de Morgana), continente proibido (elfos e anões, fechado ao resto). A história de Mary/Drácula aconteceu em Salem (ou perto), Mary fugiu para longe (Londres/outro país), Alaric volta pelo caminho inverso. Os cinco estágios são as regiões da volta/descida.
- **Prós:** mantém os nomes e o sabor geográfico das fichas; “outro país” da história ganha nome; Roderick perder o pai pode ligar com Drácula/comandantes (pendência 2 de `pendencias.md`); Morgana recrutada “em outro reino” bate com Salem distante.
- **Contras:** distâncias enormes para uma jornada a pé — precisa de elipse/tempo de viagem ou transporte; amigo de infância entre Londres e Rússia continua pedindo explicação; mapa precisa ser desenhado com cuidado para não virar aula de geografia.
- **Destrava:** mapa e tela de viagem entre estágios; **reabre:** onde fica a cidade do ritual em relação aos estágios (ver proposta 6).

**Recomendação: 3A com um toque de 3C** — mundo próprio, mesma época, lugares com os nomes das fichas, jornada geográfica pelos estágios; e um parágrafo fechando o passado comum de Alaric e Roderick (ex.: criados na mesma fronteira antes de Roderick ser chamado ao reino). Se o autor faz questão do desencontro de tempos como mistério, 3B é viável, mas cobra lore em todas as outras propostas.

---

## Proposta 4 — Calenor Silvanthir: papel narrativo

**Base travada:** elfa, mulher, mundo paralelo/reino élfico, aura verde, espada + arco e flecha + magia, serena e alerta. **Pergunta:** o que ela sabe/faz na história além de ser a arqueira encontrada no caminho — e por que um mundo paralelo entra na trama?

### Opção 4A — Guardiã do selo: ela sabe o que os outros não sabem
O reino élfico guarda a memória da Blood Song/selo. Calenor atravessou para este mundo porque a quebra do selo também ameaça o dela. É a voz serena que mantém o grupo inteiro; a aura verde é a que o Abismo/Lúcifer não consegue imitar (como no 05, foco no Estágio 5). Ela conhece a regra da sexta voz antes dos outros, mas não pode cantar sozinha.
- **Prós:** justifica mundo paralelo com função, não enfeite; dá a ela arco próprio (proteger dois mundos); sustenta o clímax musical da opção 1A; contrasta com Morgana (as duas sabem segredos, de naturezas opostas).
- **Contras:** pode virar “personagem que explica a lore”; precisa limitar o que ela sabe para não resolver a trama pelos outros; se a proposta 1 for 1B/1C, o papel precisa ser reescrito.
- **Destrava:** falas dela nos estágios 4–5, tema musical verde/orgânico, desfecho (fica ou volta?).

### Opção 4B — Exilada/caçadora: ela veio atrás de algo que fugiu do mundo dela
Calenor não é guardiã oficial: algo do mundo paralelo (criatura, fragmento, o Anjo Caído da 130?) cruzou para cá, e ela veio caçar/recuperar. Encontra o grupo no caminho porque os alvos coincidem. Serena por disciplina de caçadora, não por sabedoria antiga.
- **Prós:** entrada natural “no caminho” como na história do autor; motivação pessoal clara sem lore pesada; arco de caçada pode fechar num chefão (130 Anjo Caído ou 140 Besta Primordial); funciona em qualquer opção da proposta 1.
- **Contras:** mundo paralelo vira origem exótica sem peso no final; a aura verde precisa de outra justificativa; menos ligação com o selo/Lúcifer.
- **Destrava:** cena de encontro e rivalidade/respeito com Borin; **reabre:** o que ela faz depois da 151.

### Opção 4C — Ponte entre mundos: ela é a prova de que o ritual ameaça mais que a Terra
Calenor chegou porque o ritual de Drácula está rasgando a fronteira entre mundos — criaturas do Estágio 5 (Criatura do Vazio, Fragmento do Mal) são vazamentos. Ela não sabe a solução, mas é quem reconhece os sinais. O reino élfico fechou as portas; ela ficou do lado de cá por escolha ou por acidente.
- **Prós:** eleva a aposta do ritual sem mudar a história familiar; explica lacaios estranhos do Estágio 5; dá a ela perda pessoal (não pode voltar enquanto o selo não fechar); combina com 1A e 1C.
- **Contras:** exige definir regras da fronteira (o que passa, quando, por quê); risco de abrir subtrama grande demais para 151 fases já cheias.
- **Destrava:** bestiário do Estágio 5 com sentido; **reabre:** final dela (volta para casa × fica).

**Recomendação: 4A se a proposta 1 for 1A; 4C se for 1C; 4B se for 1B.** Ou seja: o papel da Calenor deve ser escolhido **junto** com o mecanismo das auras, não isolado. Em qualquer caso, registrar na ficha: o que ela sabe, o que ela quer e se ela volta ao mundo dela no fim.

---

## Proposta 5 — Entrada dos companheiros antes de virarem jogáveis

**Pergunta:** a história tem ordem de recrutamento (Alaric → Roderick → Morgana → Calenor + Borin no caminho); o documento 05 tem “herói em foco” por estágio (Alaric 1, Roderick 2, Borin 3, Morgana 4, Calenor 5); a fatia vertical 1–10 é Alaric solo. Quando cada um **aparece**, quando **se junta** e quando vira **jogável**?

### Opção 5A — Entrada narrativa cedo, jogável por estágio (separar apresentação de foco)
Roderick aparece em cena no Estágio 1 (revelação da verdade, fim do estágio no máximo) e vira jogável no Estágio 2; Morgana é recrutada no caminho (fim do 1/início do 2) e vira jogável no 2 ou 3, mantendo foco pessoal no 4; Calenor e Borin são encontrados no caminho (Estágios 2–3), apresentados em cena/luta assistida, e viram jogáveis nos seus estágios de foco (Borin 3, Calenor 5 — ou antecipar Calenor para o 4). Antes de jogáveis, aparecem em diálogos, acampamento/menu e talvez como apoio não controlável em cenas.
- **Prós:** respeita a ordem do autor sem quebrar a fatia vertical solo; jogador conhece o grupo cedo e espera para jogar com cada um; foco por estágio do 05 continua valendo para o arco pessoal; tutorial de cada herói pode ser curto na estreia jogável.
- **Contras:** exige cenas e falas de apresentação para 4 heróis antes do uso; apoio não controlável, se existir, é sistema a mais (IA, balanceamento) — melhor só cena/menu; quem joga só a fatia vertical não vê o grupo (aceitável: é fatia).
- **Destrava:** roteiro de cenas por estágio, tela de grupo, ordem de produção de sprites/áudio por herói.

### Opção 5B — Jogável assim que entra (recrutamento = desbloqueio)
Cada herói vira jogável na fase seguinte ao recrutamento: Roderick ainda no Estágio 1 (após a revelação), Morgana no 2, Calenor e Borin quando encontrados (2–3). A partir daí o jogador troca de herói livremente (ou por fase).
- **Prós:** recompensa imediata; grupo completo cedo, como na história (“juntos, lutam”); menos cenas de espera; variedade de gameplay aparece antes.
- **Contras:** produção pesada cedo (4 heróis completos: animação, golpes, áudio, balanceamento) antes de validar o combate com um; tutorial e dificuldade das fases 11–30 precisam considerar vários heróis; fatia vertical continua solo, mas o salto de escopo logo depois é grande.
- **Destrava:** seleção de herói; **bloqueia:** cronograma — vira o caminho mais caro.

### Opção 5C — Um herói por estágio, grupo só se forma no fim
Mantém o 05 ao pé da letra: cada estágio é jogado principalmente com seu herói em foco, os outros são citados/ausentes, e o grupo completo só joga junto no Estágio 5 (ou na 151). A ordem de recrutamento da história vira pano de fundo contado, não encenado.
- **Prós:** produção mais simples e focada; cada estágio ensina um herói; balanceamento por estágio mais controlado.
- **Contras:** contradiz a história do autor (recrutam e seguem juntos); jogador pode passar 100 fases sem ver o grupo junto; revelação de Roderick e recrutamento de Morgana perdem cena; troca de herói forçada pode frustrar quem gostou do Alaric.
- **Destrava:** cronograma enxuto; **reabre:** como contar a jornada sem o grupo em cena.

**Recomendação: 5A.** É o ajuste mínimo que o documento de reconciliação já apontava: entrada segue o autor, foco segue o 05, fatia vertical segue solo. Definir junto: fase exata de apresentação de cada um e se há acampamento/menu de grupo entre fases.

---

## Proposta 6 — Mary e Salem ficam? Com que peso?

**Pergunta:** Mary e Salem nasceram como **sugestões** do autor (“nome sugerido”, “pode se chamar Salem”). As fichas fixaram **Morgana Salem** (sobrenome) e Salem como origem dela no continente americano. Mary continua sem confirmação formal e Salem tem três usos possíveis: cidade da fuga, reino de bruxas da Morgana e cidade do ritual. O que fica?

### Opção 6A — Mary fica; Salem é uma só: fuga, bruxas e ritual no mesmo lugar
Mary é o nome definitivo da mãe. Salem é a cidade de onde ela fugiu, que depois virou (ou sempre foi) terra de bruxas — Morgana Salem carrega o nome do lugar/linhagem — e é para Salem, agora feita inferno por Drácula, que o grupo volta para impedir o ritual. A jornada é um retorno.
- **Prós:** fecha o círculo emocional (voltar ao lugar da tragédia); explica o sobrenome da Morgana e por que ela sabe segredos; um lugar só para desenhar/contar, com camadas (passado × presente infernal); nome Salem combina com acusação de bruxaria.
- **Contras:** concentra muita coisa num lugar só (precisa explicar como cidade de padres/rei virou reino de bruxas); se Salem fica no continente americano e Alaric em Londres, a volta é longa (liga com a proposta 3); risco de confundir “Salem cidade” com “Salem sobrenome” sem uma fala que amarre.
- **Destrava:** mapa (destino final), origem da Morgana, cena de retorno; glossário confirma Mary/Salem sem “pendente”.

### Opção 6B — Mary fica; Salem é só da Morgana; a cidade da fuga/ritual tem outro nome (ou nenhum)
Mary confirmado. Salem é o reino/cidade das bruxas de onde Morgana vem (e seu sobrenome). A cidade onde Mary e Drácula viviam — e onde o ritual será feito — é outra, a nomear pelo autor (ou fica “a cidade” sem nome, como na história contada).
- **Prós:** separa os lugares e evita a confusão de três Salems; Morgana ganha origem própria sem carregar a tragédia inteira; autor pode batizar a cidade final com nome de peso próprio.
- **Contras:** mais um nome/lugar para criar e explicar; perde o retorno circular da 6A; sobrenome Salem continua pedindo uma linha de explicação.
- **Destrava:** glossário parcial; **reabre:** nome e visual da cidade do ritual (cenário do Estágio 5?).

### Opção 6C — Mary e Salem saem/trocam: autor renomeia mãe e cidade
Se o autor não se apega aos nomes sugeridos, mãe e cidade ganham nomes definitivos novos, e Morgana pode manter Salem como sobrenome de linhagem de bruxas sem ligação com a cidade. A estrutura da história não muda, só os nomes.
- **Prós:** liberdade total de nomeação agora, antes de gravar diálogo/áudio; evita associações indesejadas com a Salem histórica real, se isso incomodar.
- **Contras:** Mary/Salem já circulam em vários documentos e na memória do projeto — trocar exige varredura em glossário, fichas e falas; sem ganho narrativo claro, é retrabalho.
- **Destrava:** nada estrutural; **bloqueia:** glossário e qualquer gravação de voz até fechar os nomes.

**Recomendação: 6A**, se o autor gosta do retorno ao mesmo lugar — é a opção com mais peso emocional pelo menor custo. Se ele prefere separar, 6B. Em qualquer caso, confirmar **Mary** como nome definitivo (ou trocá-lo agora, na 6C) porque abertura, fichas de voz e glossário dependem disso.

---

## Proposta 7 — Por que Alaric é mais forte que o pai?

**Pergunta:** a história diz “de alguma forma, mais forte que o pai” e a pergunta aberta original é: sangue vampírico + ciência da mãe? A resposta define a aura vermelha, o Ultimate e o confronto da 150.

### Opção 7A — Sangue + ciência: metade homem, metade vampiro, criado pela mãe que aprendeu com Drácula
A força é herança dupla: o sangue vampírico dá poder, o lado humano dá controle (Drácula, vampiro inteiro, é consumido pelo ódio/sede); e Mary ensinou ao filho a ciência que aprendeu — ele luta com conhecimento, não só instinto. A aura vermelha é esse sangue controlado.
- **Prós:** responde à pergunta original do autor com as peças que ele mesmo deu; tema bonito (o que a mãe ensinou vence o que o pai virou); justifica Alaric equilibrado/preciso da ficha; não precisa de mitologia nova.
- **Contras:** “ciência” precisa virar algo visível no jogo (golpe elemental de grande alcance? leitura de inimigos? alquimia?) ou fica só no texto; força maior que a do pai continua precisando de uma frase de regra (controle > poder bruto).
- **Destrava:** ficha de voz do Alaric, descrição da aura vermelha, cena da revelação.

### Opção 7B — Aura/nota: ele carrega a nota que falta ao pai
Na fusão 1A, Alaric é forte porque a aura dele é uma das vozes do selo — e, sendo filho de Drácula, a nota dele “responde” ao fragmento que o pai guarda. Drácula tem poder bruto maior; Alaric tem a chave. Sozinho ele não vence o pai no braço: vence com o grupo cantando junto.
- **Prós:** amarra força, aura, fragmentos e desfecho em uma regra só; evita “protagonista mais forte que tudo” e reforça o grupo; a 150 vira confronto de chave × fechadura, não só de dano.
- **Contras:** enfraquece a frase do autor (“mais forte que o pai”) se ele quer superioridade literal; depende da proposta 1 ser 1A; exige explicar por que o filho de Drácula nasceu com uma nota.
- **Destrava:** mecânica narrativa da 150/151; **reabre:** balanceamento (Alaric não pode ser fraco demais jogável).

### Opção 7C — Os dois: sangue + ciência + aura (força completa, com custo)
Alaric soma as três fontes — e paga por isso: a aura vermelha cobra (fome, perda de controle no Ultimate, risco de virar o que o pai virou). Ele é mais forte que Drácula, mas cada uso grande o aproxima do monstro. O grupo (e a memória de Mary) é o que o segura.
- **Prós:** protagonista com poder e conflito interno; Ultimate ganha sentido dramático e sonoro; tema espelha o pai (ódio consome × amor segura); funciona com 1A ou 1B.
- **Contras:** mais sistemas para explicar (custo da aura) e risco de virar clichê se o custo não aparecer no gameplay; exige decidir se há consequência jogável ou só narrativa.
- **Destrava:** direção do Ultimate e do tema musical do Alaric; **reabre:** se o custo entra no balanceamento.

**Recomendação: 7A como base, com o custo da 7C só no Ultimate** (sem sistema novo: o Ultimate soa/age como o lado vampírico soltando, e a fala dele depois mostra o esforço de voltar). Se a proposta 1 for 1A, somar a leitura da 7B na cena da 150 — ele vence o pai com o grupo, não sozinho.

---

## 8. Resumo das recomendações (para o autor escolher)

| # | Decisão | Recomendação | Alternativa limpa |
|---|---|---|---|
| 1 | Auras/fragmentos/selo | **1A** — fragmentos chaves do ritual, auras vozes do selo, sexta voz na 151 | 1C (híbrido enxuto) |
| 2 | Destino de Drácula (150) | **2A** — descobre o filho entre as formas, sacrifício contra Lúcifer | 2B (morte sem redenção) |
| 3 | Cronologia/origens | **3A+3C** — mundo próprio, mesma época, jornada geográfica | 3B (tempos desencontrados pelo selo) |
| 4 | Calenor | **Depende da 1**: 4A com 1A, 4C com 1C, 4B com 1B | — |
| 5 | Entrada dos companheiros | **5A** — apresentação cedo, jogável por estágio, foco do 05 mantido | 5B (jogável ao entrar, mais caro) |
| 6 | Mary/Salem | **6A** — Mary fica; Salem única (fuga = bruxas = ritual, retorno) | 6B (Salem só da Morgana) |
| 7 | Força maior de Alaric | **7A** (+ custo da 7C no Ultimate; leitura 7B na 150 se 1A) | 7C completa |

**Ordem sugerida de escolha:** 1 → 4 e 7 (dependem da 1) → 2 → 6 → 3 → 5. Com a 1 escolhida, abertura, diálogos e áudio destravam; com a 5, o roteiro de cenas e a ordem de produção dos heróis destravam.

**Perguntas que continuam do autor e não viraram proposta aqui** (de `pendencias.md`): Roderick perdeu o pai por causa de Drácula — é assim que ele sabe a verdade?; quando exatamente Drácula descobre o filho (antes da 150 ou nela)?; Alaric sabe desde o início que é metade vampiro?; o que Morgana sabe sobre o ritual/sexta voz? Essas quatro respostas entram nas cenas, mas não bloqueiam as escolhas acima.

---

## 9. Áudio e localização — estado atual e lacunas

### 9.1 O que existe (documento, não arquivo)

- **Plano de áudio completo no papel** (`05-narrativa-audio.md`): identidade “tema que se completa”, temas por estágio (“A Mata que Respira”, “O Véu do Meio-Dia”, “Ordens Antigas”, “A Pira”, “A Sexta Voz”), temas de chefões monstros × comandantes humanos, Lúcifer forma humana quase em silêncio × forma demônio com sexta voz dominante, lista de SFX por categoria, mixagem (telegrafia acima de tudo, ducking em diálogo/Ultimate, espacialização estéreo, teste em celular/fone/PC, volumes separados).
- **Lista de assets da fatia vertical** (`07`, seção 5): **107 assets** (11 música, 7 ambiente, 24 SFX do herói, 50 de inimigos/chefão, 15 de interface), 74 P0 / 29 P1 / 4 P2, com especificação técnica (OGG 48 kHz, loop perfeito, camadas de intensidade com mesmo BPM/tonalidade/compassos, WAV master, 3 variações, prioridades).
- **Localização desenhada** (`07`, seções 2–4): glossário pt-BR, convenção de chaves `dominio.contexto.identificador`, arquivos por domínio/idioma, regras (sem texto em código/imagem, +40% de comprimento, pseudo-localização, fallback pt-BR), **41 chaves de diálogo das fases 1–10** remapeadas para a ordem canônica de ensino, com contexto de tradutor por fala.
- **Acessibilidade** (`05`): legendas ligadas por padrão com nome/cor, 3 tamanhos de texto, redução de flashes/tremor, remapeamento, assistências, contraste, pausar/pular com resumo em diário.

### 9.2 O que está desatualizado nos documentos (não usar sem corrigir)

- **Nomes antigos:** glossário, chaves e IDs de áudio usam Libras/Príncipe/Elfa/Anão Guerreiro, Soberano das Trevas, Vizir/Castelão/Guardião da Pira e inimigos antigos (Lobo de Raízes, Corvo do Pântano, Vulto, Druida, Ogro). Valem as fichas de 2026-12-24: Alaric/Roderick/Morgana/Calenor/Borin, Drácula 150, chefões humanos Senhor da Floresta/Sultão das Areias/Senhor do Castelo/Senhor do Submundo, lacaios novos (fatia vertical: Galho-Vivo, Sapo-Gigante Venenoso, Névoa-Espectral, Raiz-Subterrânea, Inseto-Carne, Espírito da Árvore Morta, Cascudo Apodrecido; Guardião invoca Galho-Vivo).
- **Motor:** o `07` fala em importação de tradução do **Godot 4** e formato CSV/JSON a decidir (P-11). O motor agora é **Umbra25D v1.1.0**, e texto/menus/diálogos/localização e áudio **não estão descritos no dossiê do motor** (`pendencias.md`) — formato-fonte, importação, fontes, reprodução de loops/camadas e limites de vozes simultâneas precisam ser confirmados com o Antigravity/motor antes de produzir arquivo final.
- **Diálogos 1–10:** as 41 chaves continuam aproveitáveis como estrutura (chave descreve significado, não texto), mas falas que citam fragmento/cançao/“ele” dependem da proposta 1; nomes de quem fala e dos inimigos precisam trocar; as 3 falas `[novo]` e a reescrita do lançador aguardam aprovação (P-06); regra de menção narrativa antes da hora (P-07) e caixa alta do Guardião (P-08) seguem abertas.

### 9.3 Lacunas (o que falta produzir/decidir)

**Áudio**
1. **Nenhum arquivo de áudio existe no clone** (verificado: sem `.ogg`/`.wav`/`.mp3` no repositório) — tudo é especificação. Falta: compor/produzir tema do Estágio 1 e do Guardião, kit de combate do Alaric e ambientes P0 da fatia vertical.
2. **Só a fatia vertical tem lista de assets.** Faltam listas dos Estágios 2–5, dos outros 4 heróis (Slots 1–4 com timbre por aura, Ultimate com nota de cada um), dos 15 chefões restantes e, em especial, **Drácula (humano/monstruoso) e Lúcifer (humano/demônio)** — que dependem das propostas 1 e 2.
3. **Vozes:** hoje o plano é texto + sons curtos sem fala (grunhidos/esforço), dublagem só futura pt-BR/inglês. Falta decidir se chefões humanos/Drácula/Lúcifer terão voz gravada ou só legenda + timbre; fichas de voz existem para os 5 heróis, **não** para Drácula, Mary (se houver cena/memória), comandantes e Lúcifer.
4. **Mixagem/loudness e limites no mobile** (P-12): alvos de loudness, nº de vozes simultâneas, comportamento das camadas de intensidade no Umbra25D — tudo a validar em playtest/aparelho de referência.
5. **IDs de áudio precisam de remapeamento** para os nomes novos antes de qualquer produção, para não gerar arquivo com nome morto (ex.: `sfx_libras_*` → Alaric; inimigos antigos → lacaios das fichas).

**Localização**
6. **Glossário precisa de revisão completa** com nomes travados (heróis, 45 lacaios, 16 chefões, 10 cenários, Drácula/Lúcifer) e com o resultado das propostas 1 e 6 (Mary/Salem/cançao/selo deixam de ser “pendentes” ou saem).
7. **Só existem chaves de diálogo das fases 1–10.** Faltam: abertura, fases 11–151, UI/menus/HUD, heróis, bestiário (45 lacaios + 16 chefões), golpes/itens, nomes de estágios/fases e textos de sistema — a estrutura de arquivos por domínio já está desenhada no `07`, falta preencher.
8. **Formato-fonte e pipeline no Umbra25D** (CSV × JSON, importação, fontes com cobertura latina, quebra de linha, +40%) — bloqueado pela confirmação do motor (item 9.2).
9. **Padrões abertos menores:** “Aura/aura” na UI e nome diegético ou não para checkpoint (P-10); caixa alta nas legendas do Guardião (P-08); o que se traduz nos nomes novos (ex.: Stonefist, Silvanthir, von Kreiger, Arthurion — presumir não traduzir, confirmar no glossário).

**Narrativa (lacunas que o áudio/localização esperam)**
10. Sem as escolhas das propostas 1, 2 e 6, **não dá para fechar** abertura, temas de Drácula/Lúcifer, falas dos comandantes (a quem servem: Drácula, a voz, o ritual?) nem o texto final. O que pode andar já, sem risco: P0 da fatia vertical (Estágio 1/Guardião), estrutura de chaves, glossário de nomes travados e acessibilidade.

---

*Fim das propostas. Nenhuma opção acima é decisão: a escolha é do Alexsandro, e o documento seguinte (roteiro/áudio/localização atualizados) só deve ser escrito depois dela.*
