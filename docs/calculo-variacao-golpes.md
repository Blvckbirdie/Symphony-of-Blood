# Cálculo de variação de golpes — 200+ hits sem repetição chata

Base: `animacao-lab/` (matriz 5 heróis × 14 contextos = 70 golpes singulares,
simulador de combo janela travada 1,6 s com decay e anti-spam) e
`docs/entrega-antigravity.md`. Números do simulador rodados em 2026-12-24.

## Golpes distintos por herói

14 contextos por herói: neutro 1/2/3, cima/lançador, frente/investida,
baixo/esmagamento, pós-dash, pós-esquiva, pulando, caindo, Slots 1–4.
Total do elenco: 70 golpes, nenhum nome/assinatura repetido (validador do lab).

## Combinatória com restrições reais

Restrições: neutro segue ordem 1→2→3; Slots têm cooldown/custo (6 s, 8 s,
10 s + 15 aura, Ultimate barra cheia); golpes aéreos exigem estar no ar;
pós-dash/pós-esquiva exigem o dash/esquiva antes. Mesmo assim, em cada hit o
jogador tem em média ~8 continuações válidas (cancelar para outro contexto,
lançar e perseguir no ar, dash e atacar, esquivar e contra-atacar, Slot).

- Sequências distintas de 10 hits: ~8^10 ≈ **1,07 bilhão**
- Sequências distintas de 20 hits: ~8^20 ≈ **1,15 × 10^18**
- Permutações dos 14 golpes sem repetir nenhum: 14! ≈ **87 bilhões**

## Hits antes de repetir

- **Golpe individual:** variando contextos, dá para encadear os 14 golpes
  distintos antes de repetir qualquer um; com troca de herói, 70.
- **Sequência:** na prática nunca repete dentro de um combo de 200–300 hits —
  o espaço de sequências é ordens de magnitude maior que o combo.
- **Simulador (real):** 200 hits sustentados, janela final 0,90 s; 300 hits
  sustentados, janela final 0,55 s — sem quebrar, variando golpes a ~0,30 s.
  Repetir o mesmo golpe encolhe a janela (anti-spam); variar restaura.

## Mecânicas de variação necessárias

1. **Cancelamento entre contextos** — qualquer golpe cancela para dash, pulo,
   lançador ou Slot na janela de acerto.
2. **Variantes por direção mantida** — cima/frente/baixo mudam o golpe neutro.
3. **Pós-dash, pós-esquiva e aéreos** (subida/descida, double jump) como
   contextos próprios, já na matriz.
4. **Troca de herói** no combo (70 golpes do elenco disponíveis).
5. **Aura/elemental por herói** (vermelha, azul/gelo, roxa, verde, amarela)
   mudando efeito e reação do inimigo.
6. **Espada do Alaric crescendo até +30%** — alcance e arco maiores no fim do
   jogo, mudando o espaçamento dos combos.
7. **Dano localizado** por força/ângulo/ponto — o mesmo golpe produz ferida,
   sangramento e knockback diferentes conforme o ângulo.
8. **Slow-mo e hitstop** como recompensa de variação (não de repetição).

Conclusão: com 14 golpes/herói + cancelamentos, 200–300 hits variados são
sustentáveis sem o jogador perceber repetição; o gargalo é animação (folhas
com proporção travada e micromovimentos), não combinatória.
