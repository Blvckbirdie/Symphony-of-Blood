# Blood Song — Lista de passos até a conclusão

> Análise consolidada da retomada de 2026-12-24, a partir da leitura integral dos
> repositórios Blvckbirdie/Symphony-of-Blood (95 arquivos) e Blvckbirdie/umbra25d
> (129 arquivos) e dos testes executáveis rodados neste lado. Cânone travado:
> Umbra25D Engine v1.1.0 como motor (substituto de Godot/Unity), PC e mobile,
> arte gótica à mão, 151 fases, 5 heróis de nomes reais, 45 lacaios, 10 cenários,
> 16 chefões (Drácula 150 e Lúcifer 151, duas formas), fatia vertical 1–10 com Alaric.
> Propostas estão marcadas como propostas; nada aqui decide pelo autor.

## Diagnóstico em uma página

**Funciona (testado):** pipeline CSV→JSON (`ferramentas/csv_para_umbra.py dados`
exit 0, 0 erros, 5 JSON gerados; exemplo quebrado reprova com os 8 erros plantados);
`animacao-lab` 16/16 testes; ECS, física 120 Hz, Combat2D, EnemyAI, câmera, áudio
desktop, save CRC32 e hot-reload existem no Umbra25D; já há código de jogo no motor
(`games/umbra_descent/`, campanha/combate/dark cartoon) ainda não validado.

**Falta:** flipbook 2D, texto/UI/menus/localização e mobile inteiro no motor;
dados além da fatia vertical (heróis 1/5 com números, lacaios 7/45, chefões 1/16,
fases 10/151); assets no repositório (zero imagens; GIFs com a M, pausado);
ficha técnica estética do autor; GDD/demo validados.

**Errado:** CSVs, prompts e ferramentas ainda no cânone antigo (Libras e elenco
antigo, cenas .tscn, fraqueza a fogo, esquemas de 35 inimigos); remapeamento trocou
nome sem redesenhar comportamento de 4 lacaios; código do motor com 8 chefões de
nomes inventados; `andamento/` desatualizado; meta de 200–300 hits incompatível
com HP/dano atuais da fatia (decisão do autor).

**Modificar:** ver passos abaixo. Ordem por dependência; portão da fatia vertical
antes de qualquer produção em escala.

## Passos

### Marco 0 — Fundação (antes de gameplay novo)
1. **Validar o retorno existente** (`games/umbra_descent`) contra o cânone — issue 1.
   Dono: Amy (roteiro pronto) + Antigravity/autor (evidência). Aceite: checklist
   C-01…C-16 com divergências registradas; 16 chefões, nomes reais, Umbra25D.
2. **Inventário e extensões mínimas do motor** — issue 3: flipbook orientado a
   dados (atlas+sidecar, quad texturizado com uv_rect), fonte-atlas pt-BR + UI
   enxuta + strings por chave. Dono: Antigravity, especificação Amy/M.
   Aceite: sprite à mão animado em tela a 60 fps; menu/diálogo pt-BR com acentos.
3. **Spike mobile Android** — issue 7: aparelho de referência (autor decide),
   piso Vulkan 1.3 medido, multitouch, suspender/retomar, save. Dono: Antigravity.
   Aceite: critérios escritos antes (60 fps/10 min, 3 toques, 10× resume).
4. **Migrar dados e ferramentas ao cânone** — issue 4: CSVs com nomes reais,
   comportamentos redesenhados dos 4 lacaios, esquemas 45/16, prompts corrigidos.
   Dono: Amy/M. Aceite: pipeline exit 0 sem IDs antigos; validador aprova o cânone novo.
5. **Ficha técnica estética** — issue 2: autor dita, agentes estruturam.
   Aceite: ficha preenchida e consumível pelos agentes de design.

### Marco 1 — Combate jogável
6. Herói Alaric jogável no Umbra25D (movimento Castlevania, combate direcional,
   slots, poções, HUD) com flipbook da fatia. Dono: Antigravity. Aceite: prompt
   03–05 corrigidos executados e validados; decisão do autor sobre 200–300 hits × HP.
7. Playtest de feel com o autor (velocidade/peso/dificuldade) e ajuste de números.

### Marco 2 — Fatia vertical 1–10 (portão)
8. Fases 1–10 completas (ondas, checkpoints, Guardião 65/35% invocando Galho-Vivo),
   áudio P0, menus e save — issue 5. Dono: Antigravity + agentes.
   **Portão:** playtest aceito pelo autor antes de escalar. Sem portão, não há Marco 3.

### Marco 3 — Estágio 1 completo e sistemas
9. Fases 11–30, Senhor da Floresta, desbloqueios, customização de slots,
   progressão/economia (se o autor aprovar), acessibilidade e localização.
10. Arte da fatia e do estágio: concepts 4-por-imagem, GIFs revisados (pacote da M
    quando voltar), cenários 1–2 com textura viva — issues 6 e 9.

### Marco 4 — Estágios 2 a 5
11. Conteúdo em escala só após o portão: 36 lacaios restantes com ficha, chefões
    40–140 (fichas 100/110/130/140 já propostas), cenários 3–10, heróis 2–5 jogáveis
    conforme entrada narrativa aprovada (issue 8).
12. Decisões narrativas do autor (issue 8) aplicadas a diálogos, áudio e chefões finais.

### Marco 5 — Final e lançamento
13. Drácula 150 e Lúcifer 151 (duas formas), desfecho conforme proposta aprovada.
14. Port mobile completo (Android e avaliação iOS), performance 60 fps, builds
    Windows/Android/iOS, QA final, lojas e lançamento.

## Bloqueios e donos
- **Autor:** ficha estética, aparelho mobile, propostas da issue 8, decisão
  200–300 hits × HP, playtests e portões.
- **M (pausada no limite):** pacote de GIFs/PNGs, conferências, lacaios restantes.
- **Antigravity:** GDD/demo, extensões do motor, implementação da fatia.
- **Amy/agentes:** especificações, dados, validação, PRs e esta lista.
