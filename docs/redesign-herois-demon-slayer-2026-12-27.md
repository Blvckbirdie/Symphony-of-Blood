# Redesign dos heróis — traço Demon Slayer (2026-12-27)

## Veredito do autor
Em 2026-12-27 às 19:19 (-03), sobre a folha de veredito dos cinco heróis
reconstruídos: **“Ficou bacana, mas ainda está distante do design de
Demons Slayer”**. A versão anterior era pintada/fotorrealista demais; o
pedido é o traço anime Demon Slayer (Kimetsu no Yaiba / ufotable), sem
copiar personagens, figurinos-assinatura, padrões específicos (ex.: xadrez
verde/preto) nem assets da obra. Identidade gótica própria do Blood Song.

## O que foi feito (teste, não arte final)
- Folha nova dos cinco lado a lado com nome/aura:
  `folha-veredito-herois-demon-slayer-teste.png` (2400×1350).
- Referências individuais transparentes (alfa, recortadas da folha):
  `alaric-von-kreiger-…`, `roderick-arthurion-…`, `morgana-salem-…`
  (sem chapéu), `calenor-silvanthir-…`, `borin-stonefist-…`
  (`*-referencia-demon-slayer-teste.png`), mais
  `herois-lineup-transparente-teste.png` e
  `alaric-acao-demon-slayer-teste.png` (Alaric solo em ação).
- Pipeline reproduzível: `processar.py` (remoção de fundo por componente,
  limpeza de fragmentos dos vizinhos, folha anotada).
- Alaric corrigido: presença de protagonista (frente, aura vermelha
  ukiyo-e, espada longa fina, olhos carmesim), sem o vazamento/apagamento
  da folha anterior. Roderick com aparência única e consistente: cabelo
  castanho escuro preso + barba curta escura (resolve a divergência
  barba ruiva × cabelo escuro). Morgana sem chapéu.

## Fiscalizador — distância elemento a elemento vs. estilo Demon Slayer
| Elemento | Veredito | Observação |
|---|---|---|
| Linha de tinta forte/variável | PASSA (teste) | Contorno preto definido em todos os cinco |
| Rosto anime (olhos grandes, íris, brilho) | PASSA (teste) | Olhos coloridos por aura, sobrancelha marcada |
| Cabelo em mechas esculpidas + brilho em faixa | PASSA (teste) | Silhueta própria por herói |
| Padrão geométrico/gótico no figurino | PASSA (teste) | Losangos (Alaric/Borin), listras góticas (Roderick), arabesco dourado (Morgana), losango-folha (Calenor) |
| Cel shading duro 2–3 tons | PASSA (teste) | Sem pintura fotográfica/textura realista |
| Aura ukiyo-e na cor do herói | PASSA (teste) | Chamas/ondas com contorno de tinta |
| Proporção anime heroica / pose | PASSA (teste) | Borin mais baixo e largo, como anão |
| Recorte/alfa limpo | NÃO PASSA ainda | Bolsões claros residuais entre chamas e microfragmentos de vizinho nas bordas; limpar antes de produção |
| Folha de poses de combate no novo traço | NÃO PASSA ainda | Só Alaric tem pose de ação nova; demais heróis e chefões seguem com poses antigas até gerar folhas novas |
| Arte final | NÃO PASSA | Aguardando veredito visual do autor sobre esta folha |

## Próximo passo
Veredito do autor sobre a folha nova. Aprovado o traço, gerar folhas de
poses/GIFs dos cinco heróis e dos chefões a partir destas referências,
começando pelo Alaric, e fechar os 517 sem depender da M.
