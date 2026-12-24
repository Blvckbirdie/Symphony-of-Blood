# Blood Song — Fontes licenciadas (decisão)

> **Nota de decisão:** decisão tomada sob delegação do autor em **2026-12-24**
> (“gerar grau de sangue e fontes com base no já estipulado”), para o jogo
> hack and slash gótico desenhado à mão (traço tipo Demon Slayer / dark
> cartoon), **Android, iOS e PC jogáveis** (legibilidade mobile é o piso), texto em **pt-BR**. Todas as fontes
> escolhidas foram verificadas na web em 2026-12-24 quanto a licença,
> cobertura latina e pesos. O que não foi verificado foi rejeitado (ver §5).
> URLs abaixo são copiadas verbatim dos resultados de busca — nenhuma foi
> inventada ou reconstruída a partir de domínio.

## 1. Decisão final (uma por papel + fallback)

| Papel | Fonte escolhida | Pesos a embarcar | Fallback |
|---|---|---|---|
| **1. Título / logo / capítulos / nomes de chefões** | **Grenze Gotisch** | 600, 700, 800 (variável 100–900) | Pirata One 400 (só logo grande) |
| **2. UI / HUD / menus / botões** | **Alegreya Sans** | 500, 700, 800 (+ itálico 400/700 se houver ênfase) | Inter 600/700 |
| **3. Diálogos / texto corrido / lore** | **Alegreya** (serifa) | 500, 700 + itálico 500 (variável 400–900) | Spectral 400/500/600 + itálico |
| **4. Números / dano / HP / contadores** | **Inter** com figuras tabulares (`tnum`) | 700, 800 (variável 100–900) | Spectral com figuras tabulares |

São 4 famílias principais + 1 fallback de logo. Embarcar **só os pesos
listados**, com subset **latin + latin-ext**, nunca a família inteira.

## 2. Verificação por fonte escolhida

Critério de pt-BR: cobertura **latin + latin-ext**, que inclui os caracteres
do português brasileiro — Á À Â Ã Ç É Ê Í Ó Ô Õ Ú e minúsculas
á à â ã ç é ê í ó ô õ ú (o trema ü/Ü só resta em nomes estrangeiros, mas
também está no latin-1). String de aceite obrigatória no motor (§6).

### 2.1 Grenze Gotisch — título/logo
- **Licença:** SIL Open Font License **1.1** (OFL-1.1), uso comercial livre,
  incluindo apps, logos e produtos vendidos; proibido vender o arquivo da
  fonte isolado.
- **pt-BR:** subsets **latin, latin-ext, vietnamese** — confirmado; uma das
  fontes consultadas lista explicitamente “Portuguese” no subset Latin.
- **Pesos:** 9 pesos, 100–900, fonte variável (`wght`), sem itálico.
  Usar 700/800 no logo e nomes de chefões, 600 em títulos de capítulo.
- **Legibilidade mobile:** blackletter contemporânea de contadores abertos;
  as maiúsculas são a parte gótica/ornamental e as minúsculas são mais
  calmas, próximas de uma romana com cortes angulados — por isso lê em
  Title Case onde uma textura histórica não leria. **Regra:** nunca texto
  longo nem caixa-alta longa (vira textura); só palavras curtas e grandes.
- **Obter:** https://www.fontarray.com/font/google-grenze-gotisch ·
  https://thatsmyfont.com/fonts/grenze-gotisch
- **Fallback — Pirata One:** OFL-1.1 (nome reservado “Pirata”), peso único
  400, subsets latin + latin-ext confirmados, com lista de acentuados
  incluindo À Á Â Ã Ç È É Ê Ì Í Î Ò Ó Ô Õ Ù Ú Û. Textura gótica simplificada
  e otimizada para tela, mas condensada e sem bold: só serve como logo
  alternativo em tamanho grande (≥ 32 dp), nunca em menu/HUD.
  Obter: https://www.fontarray.com/font/google-pirata-one ·
  https://profont.net/fonts/pirata-one/

### 2.2 Alegreya Sans — UI/HUD/menus
- **Licença:** OFL-1.1, uso comercial livre (apps, logos, produtos).
- **pt-BR:** subsets latin, latin-ext (+ cirílico, grego, vietnamita).
- **Pesos:** 7 pesos (100, 300, 400, 500, 700, 800, 900), cada um com
  itálico, estática (sem variável; sem 200/600 — planejar hierarquia com
  500 → 700 → 800). Embarcar 500/700/800.
- **Legibilidade mobile:** sans humanista companheira da Alegreya, com o
  mesmo ritmo caligráfico — casa com o desenho à mão sem virar fonte
  “tech”. Boa em rótulo curto e botão; evitar 100/300 em tela pequena.
- **Obter:** https://www.fontarray.com/font/google-alegreya-sans
- **Fallback — Inter 600/700:** se um rótulo crítico não ler em Alegreya
  Sans no aparelho de referência, Inter é a rede de segurança de UI
  (já embarcada para números, custo zero de família nova).

### 2.3 Alegreya — diálogos/texto corrido
- **Licença:** OFL-1.1, uso comercial livre (apps, logos, produtos).
- **pt-BR:** subsets latin, latin-ext (+ cirílico, grego, vietnamita);
  português listado explicitamente entre os idiomas latinos cobertos.
- **Pesos:** variável 400–900 (400, 500, 600, 700, 800, 900) + itálico
  verdadeiro. Em mobile usar **500 como peso de leitura** (o 400 fica
  fino sobre fundo escuro/cenário), 700 para nome de quem fala e ênfase.
- **Legibilidade mobile:** serifa literária humanista de ritmo caligráfico
  e textura levemente irregular — a voz “manuscrito gótico” do jogo sem
  sacrificar leitura, desde que no tamanho mínimo da §4. Figuras padrão
  são oldstyle (números se misturam ao texto): aceitável em diálogo;
  número de gameplay nunca vai nesta fonte.
- **Obter:** https://www.fontarray.com/font/google-alegreya
- **Fallback — Spectral:** OFL-1.1, latin + latin-ext (+ cirílico,
  vietnamita), 7 pesos 200–800 com itálico, desenhada para leitura em
  tela (hastes mais pesadas, contadores abertos, altura-x grande o
  bastante para segurar em 15–17 px). Se o teste no aparelho reprovar a
  Alegreya em diálogo, Spectral assume sem mudar layout.
  Obter: https://www.fontarray.com/font/google-spectral

### 2.4 Inter — números/dano
- **Licença:** OFL-1.1 (nome reservado “Inter”), uso comercial livre,
  incluindo embutir/bundlar em produto vendido.
- **pt-BR:** subsets latin, latin-ext (+ cirílico, grego, vietnamita) —
  relevante para rótulos junto ao número (“CRÍTICO”, “não”, “lições”).
- **Pesos:** variável 100–900 + eixo de tamanho óptico, itálicos
  verdadeiros. Embarcar 700/800.
- **Tabulares:** recurso OpenType de **figuras tabulares (`tnum`)**
  confirmado, além de zero cortado opcional. É o que impede HP, dano e
  contadores de “dançarem” de largura a cada troca de dígito. Altura-x
  alta ajuda leitura rápida em combate.
- **Obter:** https://github.com/rsms/inter ·
  https://www.fontarray.com/font/inter
- **Fallback — Spectral tabular:** também tem figuras tabulares
  confirmadas (além de oldstyle/lining e zero cortado), para estatísticas
  dentro de telas de lore onde um número serifado combina mais.
- **Risco de motor (aceite):** se o renderizador de texto do Umbra25D não
  suportar features OpenType (`tnum`), a decisão não cai: gerar o atlas
  já com os glifos tabulares ou forçar avanço fixo só para dígitos no
  motor. Testar com “1111 / 8888 / 1000” alinhados antes de fechar o HUD.

## 3. Justificativa estética

O traço é gótico à mão / dark cartoon, então a tipografia precisa de
**caligrafia e blackletter no display** e de **leitura limpa no resto** —
não o contrário. Grenze Gotisch entrega o gótico de verdade no logo,
capítulos e nomes de chefões (Senhor da Floresta, Sultão das Areias,
Anjo Caído, Besta Primordial, Drácula, Lúcifer), mas com minúsculas
domadas que ainda leem no celular. Alegreya + Alegreya Sans formam um
sistema único de ritmo caligráfico/humanista: o diálogo soa como
manuscrito e o menu não briga com a arte, sem cair na sans genérica de
app nem na fonte “sci-fi”. Inter entra só onde o jogador lê sob pressão
(dano/HP): aí neutralidade e dígito tabular valem mais que estilo, e o
caráter vem do tratamento — contorno escuro, cor por aura/tipo de dano,
escala no crítico — não da letra. Regra de ouro: **blackletter é tempero
de título; nunca carrega informação de gameplay.**

## 4. Tamanhos mínimos recomendados (dp; iOS ≈ pt)

| Uso | Fonte/peso | Faixa | Mínimo absoluto |
|---|---|---|---|
| Logo “Blood Song” | Grenze Gotisch 800 | 40–72 dp | 32 dp |
| Título de capítulo/fase | Grenze Gotisch 600/700 | 28–36 dp | 24 dp |
| Nome de chefão / herói (cartela) | Grenze Gotisch 700 | 24–32 dp | 22 dp |
| Botões e itens de menu | Alegreya Sans 700 | 16–18 dp | 15 dp |
| Rótulos de HUD (HP, aura, item) | Alegreya Sans 500/700 | 12–14 dp | 12 dp |
| Valores de HUD (HP/MP/ouro) | Inter 700 tabular | 14–18 dp | 13 dp |
| Diálogo | Alegreya 500, entrelinha 1,35–1,45 | 17–19 dp | 16 dp |
| Nome de quem fala | Alegreya 700 / Alegreya Sans 800 | 15–17 dp | 14 dp |
| Lore / códice / descrição de item | Alegreya 500 ou Spectral 400/500 | 15–16 dp | 15 dp |
| Dano comum flutuante | Inter 800 tabular + contorno | 18–24 dp | 16 dp |
| Dano crítico | Inter 800 tabular + contorno | 28–40 dp | 26 dp |
| Créditos / licenças | Alegreya Sans 400/500 | 11–12 dp | 11 dp |

Nada de gameplay abaixo de 12 dp. Texto sobre cenário sempre com sombra
ou contorno e contraste garantido; cor de aura nunca é o único sinal
(ícone/rótulo acompanha). Respeitar escala de fonte do sistema onde o
layout permitir (diálogo e menus, no mínimo).

## 5. Candidatas avaliadas e rejeitadas

- **Cinzel** — OFL-1.1, latin + latin-ext, 400–900 variável: verificada,
  mas é capital romana de inscrição, **só caixa-alta**, não blackletter
  gótica; ruim para nomes em Title Case e para o clima do jogo.
  Rejeitada como título. (Verificação: https://fontwell.online/fonts/cinzel/)
- **Pirata One como primária** — OFL-1.1 e latin-ext verificados, mas
  peso único 400, condensada, sem hierarquia. Rebaixada a fallback de logo.
- **IM Fell English** — OFL-1.1 verificada, mas só 400 + itálico, textura
  de prensa antiga áspera, sem bold para hierarquia, e a cobertura de
  subset não ficou confirmada no padrão exigido aqui. Rejeitada para
  UI/diálogo; no máximo enfeite grande de lore, fora do pacote.
- **EB Garamond** — OFL-1.1, latin + latin-ext, variável 400–800:
  verificada, mas Garamond é delicada para leitura mobile sobre fundo
  escuro no tamanho de diálogo. Rejeitada como diálogo primário.
- **Rajdhani** — OFL-1.1, latin + latin-ext, 300–700, sem itálico:
  verificada, mas o desenho quadrado/técnico puxa para sci-fi e
  **figuras tabulares não foram verificadas**. Rejeitada para UI primária
  e para números.
- **Inter como UI primária** — verificada e excelente, mas genérica/tech
  para menu gótico. Mantida só em números e como fallback de UI.
- **Spectral como diálogo primário** — verificada e ótima em tela, mas
  menos “manuscrito” que a Alegreya. Mantida como fallback de diálogo e
  de números tabulares.

## 6. Obrigações e aceite de implementação

1. **OFL na prática:** pode embutir/bundlar e **vender o jogo** com as
   fontes (o FAQ oficial da OFL cita expressamente games e apps mobile);
   não pode vender a fonte isolada. Incluir, na tela de créditos/“Sobre”
   e junto aos arquivos, o **copyright e o texto da licença** de cada
   família usada — só das fontes/pesos efetivamente embarcados.
   FAQ oficial: https://openfontlicense.org/documents/OFL-FAQ.txt
2. **Nomes reservados:** Pirata One (“Pirata”) e Inter (“Inter”) — se
   subsetar/modificar e redistribuir o arquivo, renomear a versão
   modificada e manter OFL. Subsetar para latin + latin-ext é permitido.
3. **String de aceite pt-BR** renderizada em cada fonte/peso, no aparelho
   Android de referência, num iPhone e na build de PC, sem glifo faltante (tofu) nem
   troca de fonte: `ÁÀÂÃÇÉÊÍÓÔÕÚ áàâãçéêíóôõú — “Não, coração: lições à
   noite, você pôde?” 0123456789` + nomes do cânone (Alaric von Kreiger,
   Roderick Arthurion, Morgana Salem, Calenor Silvanthir, Borin
   Stonefist, Senhor da Floresta, Sultão das Areias, Senhor do Castelo,
   Senhor do Submundo, Anjo Caído, Besta Primordial, Drácula, Lúcifer).
4. **Teste tabular:** HP/dano com 1111 vs. 8888 sem mudar largura total;
   se `tnum` não for suportado pelo motor, atlas tabular ou avanço fixo
   de dígitos (ver §2.4).
5. **Teste de leitura:** diálogo a 16 dp e HUD a 12 dp legíveis em tela
   pequena, com brilho baixo e sobre o cenário mais claro e o mais
   escuro da fatia vertical (fases 1–10). Se Grenze Gotisch reprovar em
   nome de chefão a 22 dp, subir tamanho/peso antes de trocar de fonte;
   se ainda reprovar, fallback Pirata One só no logo e Alegreya Sans 800
   em caixa-alta espaçada nas cartelas.
