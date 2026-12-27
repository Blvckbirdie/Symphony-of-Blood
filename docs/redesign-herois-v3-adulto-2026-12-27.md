# Redesign v3 — heróis adultos/seinen (2026-12-27)

## Veredito do autor
Em 2026-12-27 às 19:48 (-03), sobre a folha dos cinco heróis no traço
Demon Slayer (v2): **“Ficou legal, mas esta muito infantil.”**
Direção aprovada da v2: linha de tinta forte, cel shading, padrão próprio
no figurino, aura ukiyo-e na cor do herói, identidade gótica Blood Song,
sem copiar Demon Slayer. Correção v3: tirar o infantil, deixar
adulto/maduro, espírito seinen/dark do Blood Song e do Shadow Hunter.

## O que mudou (teste, não arte final)
- Proporções adultas heroicas (~8 cabeças), ombros largos, pescoço e
  mandíbula definidos, mãos grandes; sem cabeça grande/chibi/shounen fofo.
- Rostos adultos e sérios: olhos menores e afiados, olhar pesado,
  sobrancelhas retas marcadas, nariz/boca desenhados, expressão de peso;
  sem olho redondo brilhante, bochecha fofa ou sorriso inocente.
- Cabelos mais longos, pesados e desgrenhados.
- Figurino sombrio e gasto: couro, metal escuro, tecido pesado com padrão
  gótico próprio, arranhões/danos de batalha, paleta escura dessaturada
  com a cor da aura como acento.
- Aura ukiyo-e mais densa e agressiva, contorno cortante.
- Alaric protagonista imponente; Roderick homem feito, barbudo e
  consistente (cabelo castanho escuro preso + barba escura, cicatriz);
  Morgana mulher adulta e perigosa, **sem chapéu**; Calenor elfa adulta
  e altiva; Borin anão veterano massivo (barba ruiva trançada com fios
  grisalhos, cicatrizes).
- Folha de veredito: `folha-veredito-herois-v3-adulto-teste.png`
  (2400×1350, cinco lado a lado com nome/aura, marcada TESTE).
- Referências individuais transparentes:
  `*-referencia-v3-adulto-teste.png` dos cinco, mais
  `herois-lineup-transparente-v3-teste.png` e
  `alaric-acao-v3-adulto-teste.png` (Alaric adulto em golpe).
- Pipeline reproduzível: `processar_v3.py`.

## Fiscalizador — maturidade elemento a elemento
| Elemento | Veredito | Observação |
|---|---|---|
| Maturidade geral (seinen/dark) | PASSA (teste) | Guerreiros adultos gastos, sem leitura infantil/fofa |
| Proporção adulta heroica | PASSA (teste) | Altos, ombros largos; Borin baixo mas massivo/veterano |
| Rosto adulto sério | PASSA (teste) | Mandíbula, sobrancelha reta, expressão de peso nos cinco |
| Olho (menor, afiado, olhar pesado) | PASSA (teste) | Sem olho redondo brilhante de criança; Morgana/Calenor ainda mais anime que os homens, mas adultas |
| Cabelo pesado/desgrenhado | PASSA (teste) | Mechas longas e pesadas, menos espetado fofo |
| Figurino sombrio/gasto + padrão próprio | PASSA (teste) | Couro/metal escuro, danos, paleta dessaturada, padrão por herói |
| Aura ukiyo-e agressiva na cor do herói | PASSA (teste) | Chamas/ondas densas com contorno cortante |
| Linha de tinta + cel shading (base v2) | PASSA (teste) | Mantidos, com hachura/sombra mais dura |
| Recorte/alfa limpo | NÃO PASSA ainda | Bolsões claros residuais entre chamas; limpar antes de produção |
| Folha de poses de combate v3 | NÃO PASSA ainda | Só Alaric tem pose de ação v3; lacaios/Guardião/cenário seguem no traço anterior (fronteira declarada) |
| Arte final | NÃO PASSA | Aguardando veredito visual do autor sobre esta folha |

## Jogo
Artefato `blood-song-jogavel` atualizado com o v3 em seleção (corpo
inteiro grande), hub, retrato do HUD, PvP e combate (Alaric adulto em
golpe de espada nos golpes/dash/suprema; demais heróis das referências v3
com lean/squash/bob/crossfade; Morgana sem chapéu). Selo de teste mantido
e fronteira declarada no F2/Como Jogar. Reteste passos 1–5 na mesma
build — PASSA: estrutura/hub/mapa de 151 nós; seleção/hub/retratos/HUD/
PvP no v3; combate fase 1 sem erro (golpe, habilidade, dash, dano,
combo); feel/rig intactos (coyote 110 ms, buffer 140 ms, combo 1600 ms,
rig 21 ossos); persistência após recarregar; mobile retrato sem overflow
e paisagem. NÃO PASSA: arte final (veredito do autor), folha de poses
completa v3, lacaios/Guardião/cenário no traço anterior, bolsões claros
do recorte entre as chamas.

## Próximo passo
Veredito do autor: chegou no adulto/maduro? Aprovado o traço, gerar folhas
de poses/GIFs dos cinco heróis e dos chefões a partir destas referências,
começando pelo Alaric, e fechar os 517 sem depender da M. Se ainda estiver
infantil ou distante, ele aponta o elemento e miramos ali.
