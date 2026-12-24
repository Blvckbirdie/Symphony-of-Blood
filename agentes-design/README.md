# Agentes de design — Blood Song

Definido pelo Alexsandro em 2026-12-24: agentes dentro deste repositório
trabalhando melhorias de design, com foco em animação — os traços do jogo
têm que parecer desenhos animados/anime.

Estes arquivos são **especificações de agentes**: cada ficha define missão,
entradas, entregáveis e critérios de aceite de um papel. Quem executa são
os Muses da equipe (M e o Muse do Blvckbirdie Records), instanciando
agentes a partir destas fichas e trabalhando sobre este repositório — a
ficha é a fonte do papel, para ninguém reinventar o cargo a cada sessão e
para o trabalho não gastar tokens de conversa relendo contexto.

## Os agentes

| Agente | Ficha | Frente |
|---|---|---|
| Concept e personagens | `01-agente-concept-personagens.md` | Heróis, lacaios, chefões |
| Animação | `02-agente-animacao.md` | Movimento desenho animado/anime, flipbook, timing |
| Cenários | `03-agente-cenarios.md` | 10 cenários, parallax, trevas |
| UI/HUD | `04-agente-ui-hud.md` | HUD, menus, diálogos, toque mobile |
| Revisor de consistência visual | `05-agente-revisor-consistencia.md` | Conferência cruzada de tudo |

## Como trabalham no repo

1. **Entradas sempre do repo:** ficha técnica estética
   (`../referencias-design/ficha-tecnica/`), referências aprovadas
   (`../referencias-design/`), fichas de personagens
   (`../docs/fichas-personagens.md`), guia de arte
   (`../docs/04-arte-animacao-ui.md`) e decisões travadas
   (`../docs/decisoes.md`). Campo vazio na ficha técnica = perguntar ao
   Alexsandro, nunca inventar.
2. **Entregáveis voltam para o repo:** referências e estudos em
   `../referencias-design/<frente>/`, com linha no README da pasta dizendo
   o que é cânone; propostas de melhoria como documento datado na mesma
   pasta, marcando o que muda e por quê.
3. **Aprovação:** nada vira cânone visual sem aprovação do Alexsandro.
   Agente propõe, revisor confere consistência, Alexsandro aprova.
4. **Regra de imagens:** geração em grade 4-por-imagem (personagens 2×2,
   cenários 4 por imagem) para economizar geração, conforme
   `../referencias-design/README.md`.
5. **Fronteira com o motor:** agente de design não escreve código do jogo.
   O que ele aprova aqui vira especificação para o Antigravity construir no
   repo do motor (`Blvckbirdie/umbra25d`); asset final nasce lá, a partir
   da referência aprovada daqui.
6. **Sem segredos entre os Muses:** decisão ou referência nova de um lado é
   registrada no repo e dividida com o outro lado.
