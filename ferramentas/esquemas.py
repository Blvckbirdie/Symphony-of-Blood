"""Esquemas compartilhados das tabelas de dados do Blood Song.

Canon: Umbra25D v1.1.0, PC + mobile, arte gotica a mao, 151 fases /
5 estagios, 5 herois (Alaric, Roderick, Morgana, Calenor, Borin),
45 lacaios (9 por estagio), 16 chefoes, fatia vertical fases 1-10 com
Alaric. Usado por validar_pacote.py e csv_para_umbra.py para os dois
lados nao divergirem sobre o formato das tabelas.

Convencoes do CSV:
- UTF-8, cabecalho na primeira linha, separador ',' (aceita ';' de
  planilha pt-BR na leitura; a escrita oficial proposta e ',').
- Decimal com ponto (5.2). Com separador ';', aceita virgula decimal.
- Lista dentro de celula separada por '|' (ex.: limiares 0.65|0.35).
- id em snake_case sem acentos; nome_exibicao pode ter acentos.
- status: completo | parcial | pendente. Linha 'pendente' so precisa
  dos campos de identidade; numeros ainda nao definidos ficam vazios
  em vez de inventados. Excecao registrada: HP/limiares dos 16 chefoes
  e HP de Musgo-Corpo/Cobra ja calculados (hits x HP, PR 13) entram na
  linha 'pendente' sem torna-la completa; o pipeline continua pulando
  a linha ate a ficha existir.
"""

# tipo: texto | id | inteiro | decimal | booleano | lista_decimal | caminho_cena
# caminho_cena: referencia logica de cena/asset do Umbra25D (sintaxe a
# confirmar no repo do motor); vazio ate la. Residuo Godot (res://, .tscn,
# .tres, .gd) e ERRO no validador.
# obrigatorio: sempre | se_completo | opcional
# recomendado: vazio gera AVISO (campo sem fonte ainda, ex.: janela ativa)
ESQUEMAS = {
    "herois": {
        "arquivo": "herois.csv",
        "colunas": {
            "id": ("id", "sempre"),
            "nome_exibicao": ("texto", "sempre"),
            "cor_aura": ("texto", "sempre"),
            "status": ("texto", "sempre"),
            "jogavel_fatia_vertical": ("booleano", "sempre"),
            "hp_max": ("decimal", "se_completo"),
            "velocidade_corrida_ms": ("decimal", "se_completo"),
            "altura_pulo_m": ("decimal", "se_completo"),
            "tempo_apice_pulo_s": ("decimal", "se_completo"),
            "esquiva_distancia_m": ("decimal", "se_completo"),
            "esquiva_duracao_s": ("decimal", "se_completo"),
            "esquiva_invulneravel_s": ("decimal", "se_completo"),
            "esquiva_cooldown_s": ("decimal", "se_completo"),
            "aura_max": ("decimal", "se_completo"),
            "aura_por_golpe_basico": ("decimal", "se_completo"),
            "aura_por_golpe_direcional": ("decimal", "se_completo"),
            "aura_ao_receber_dano": ("decimal", "se_completo"),
            "aura_ao_morrer": ("decimal", "se_completo"),
            "pocao_cura_menor_hp": ("decimal", "se_completo"),
            # pocao escala com o HP maximo (hits x HP, PR 13): menor 35%
            # (decisao calculada), maior 70% (proposta)
            "pocao_cura_menor_pct": ("decimal", "se_completo"),
            "pocao_cura_maior_pct": ("decimal", "se_completo"),
            "janela_combo_s": ("decimal", "se_completo"),
            "cena_visual": ("caminho_cena", "opcional"),
            "nota": ("texto", "opcional"),
        },
    },
    "inimigos": {
        "arquivo": "inimigos.csv",
        "colunas": {
            "id": ("id", "sempre"),
            "nome_exibicao": ("texto", "sempre"),
            "estagio": ("inteiro", "sempre"),
            "arquetipo": ("texto", "se_completo"),  # pendente: so identidade
            "fase_introducao": ("inteiro", "se_completo"),  # pendente: fase exata a definir
            "status": ("texto", "sempre"),
            "hp_max": ("decimal", "se_completo"),
            "velocidade_ms": ("decimal", "opcional"),  # Sapo-Gigante/Raiz: velocidade a definir
            "alcance_percepcao_m": ("decimal", "opcional"),  # sem valor na fonte ainda
            "cooldown_ataque_s": ("decimal", "se_completo"),
            "telegrafia_s": ("decimal", "opcional"),  # minimo 0.45 quando preenchido
            "aura_recompensa": ("decimal", "se_completo"),
            "peso_pressao": ("inteiro", "se_completo"),  # Cascudo Apodrecido conta como 2 (fase 7)
            "cena": ("caminho_cena", "opcional"),
            "nota": ("texto", "opcional"),
        },
        "recomendadas": ["velocidade_ms", "alcance_percepcao_m", "telegrafia_s", "cena"],
    },
    "ataques": {
        "arquivo": "ataques.csv",
        "colunas": {
            "id": ("id", "sempre"),
            "dono_tipo": ("texto", "sempre"),  # heroi | inimigo | chefao
            "dono_id": ("id", "sempre"),
            "nome_exibicao": ("texto", "sempre"),
            "tipo": ("texto", "sempre"),  # neutro_1..3, cima, frente, baixo, slot_1..4, principal...
            "status": ("texto", "sempre"),
            "fase_desbloqueio": ("inteiro", "opcional"),  # so heroi
            "dano": ("decimal", "se_completo"),
            # multi-tick do combo (hits x HP, PR 13): Slot 1 conta 4,
            # Slot 2 conta 2, Ultimate conta 8, cura conta 0; hitstop
            # calibrado so nos golpes do heroi por ora
            "hits_contados": ("inteiro", "sempre"),
            "hitstop_ms": ("inteiro", "opcional"),
            "tempo_total_s": ("decimal", "opcional"),
            "inicio_janela_ativa_s": ("decimal", "opcional"),  # sem fonte ainda
            "duracao_janela_ativa_s": ("decimal", "opcional"),  # sem fonte ainda
            "knockback_x": ("decimal", "opcional"),  # sem fonte ainda
            "knockback_y": ("decimal", "opcional"),
            "atordoamento_s": ("decimal", "opcional"),
            "custo_aura": ("decimal", "se_completo"),
            "cooldown_s": ("decimal", "se_completo"),
            "telegrafia_s": ("decimal", "opcional"),
            "pesado": ("booleano", "sempre"),
            "efeito_tipo": ("texto", "sempre"),  # nenhum|cura|veneno|lentidao|prisao|invocacao
            "efeito_valor": ("decimal", "opcional"),
            "efeito_duracao_s": ("decimal", "opcional"),
            "vfx_cena": ("caminho_cena", "opcional"),
            "sfx": ("caminho_cena", "opcional"),
            "nota": ("texto", "opcional"),
        },
        "recomendadas": ["inicio_janela_ativa_s", "duracao_janela_ativa_s"],
    },
    "chefoes": {
        "arquivo": "chefoes.csv",  # sem acento: 'chefões.csv' do 01 viola a regra do proprio 01
        "colunas": {
            "id": ("id", "sempre"),
            "nome_exibicao": ("texto", "sempre"),
            "fase": ("inteiro", "sempre"),
            "estagio": ("inteiro", "sempre"),
            "status": ("texto", "sempre"),
            "hp_max": ("decimal", "se_completo"),
            "limiares_fase": ("lista_decimal", "se_completo"),  # ex.: 0.65|0.35
            "fraqueza": ("texto", "opcional"),
            "invocacao_inimigo_id": ("id", "opcional"),
            "invocacao_max_simultaneos": ("inteiro", "opcional"),
            "invocacao_max_total": ("inteiro", "opcional"),
            "janela_pos_invocacao_s": ("decimal", "opcional"),
            "cena": ("caminho_cena", "opcional"),
            "nota": ("texto", "opcional"),
        },
    },
    "fases": {
        "arquivo": "fases.csv",
        "colunas": {
            "numero": ("inteiro", "sempre"),
            "id": ("id", "sempre"),  # fase_001 .. fase_151
            "nome_exibicao": ("texto", "sempre"),
            "estagio": ("inteiro", "sempre"),
            "status": ("texto", "sempre"),
            "duracao_alvo_min_s": ("inteiro", "se_completo"),
            "duracao_alvo_max_s": ("inteiro", "se_completo"),
            "max_ativos": ("inteiro", "se_completo"),
            "inimigos_total_esperado": ("inteiro", "se_completo"),
            "novidade_golpe": ("texto", "opcional"),
            "novidade_inimigo_id": ("id", "opcional"),
            "chefao_id": ("id", "opcional"),
            "recompensa": ("texto", "opcional"),
            "ondas_status": ("texto", "sempre"),  # completo | parcial | pendente
            "nota": ("texto", "opcional"),
        },
    },
    "fase_ondas": {
        "arquivo": "fase_ondas.csv",
        "colunas": {
            "fase_numero": ("inteiro", "sempre"),
            "ordem": ("inteiro", "sempre"),
            "arena": ("texto", "sempre"),
            "inimigo_id": ("id", "sempre"),
            "quantidade": ("inteiro", "sempre"),
            "ponto_spawn": ("texto", "opcional"),  # definido na cena, nao na fonte
            "hp_override": ("decimal", "opcional"),  # ex.: Galho-Vivo tutorial fase 1 = 24
            "nota": ("texto", "opcional"),
        },
    },
    # Marcos de progressao por fase de chefao (hits x HP, PR 13, secao 9.4):
    # dano do heroi x1.00->x3.65 e HP 100->260 das fases 10 a 151;
    # entre marcos, interpolar linearmente por fase. O mecanismo que
    # entrega mult/HP (fragmentos, equipamento, nivel) segue decisao
    # de sistema do autor; esta tabela trava so quanto cada marco vale.
    "progressao": {
        "arquivo": "progressao.csv",
        "colunas": {
            "fase": ("inteiro", "sempre"),
            "dano_mult": ("decimal", "sempre"),
            "hp_max_heroi": ("decimal", "sempre"),
            "pocao_cura_menor_hp": ("decimal", "sempre"),  # 35% do HP maximo
            "pocoes_minimas_chefao": ("inteiro", "sempre"),
        },
    },
}

# Decisoes travadas verificaveis (canon 2026-12-24)
# ID curto de heroi + nome_exibicao completo (proposta da migracao issue 4;
# se o autor preferir ID completo, trocar so esta tabela e os prefixos).
HEROIS_TRAVADOS = {
    "alaric": "vermelha",
    "roderick": "azul",
    "morgana": "roxa",
    "calenor": "verde",
    "borin": "amarela",
}
HEROI_FATIA_VERTICAL = "alaric"
# Lacaios da fatia vertical, na ordem de estreia (fases 1-7). Musgo-Corpo e
# Cobra da Floresta estreiam nas fases 11-30, fora da fatia.
INIMIGOS_FATIA_VERTICAL = [
    "galho_vivo", "sapo_gigante_venenoso", "nevoa_espectral",
    "raiz_subterranea", "inseto_carne", "espirito_da_arvore_morta",
    "cascudo_apodrecido",
]
TOTAL_FASES = 151
TOTAL_CHEFOES = 16
TOTAL_INIMIGOS_COMUNS = 45
INIMIGOS_POR_ESTAGIO = 9
# IDs do elenco provisorio supersedido: referencia a qualquer um e ERRO
# (aponta a referencia velha em vez de quebrar em silencio).
IDS_SUPERSEDIDOS = {
    "libras", "principe", "elfa", "anao_guerreiro",
    "lobo_de_raizes", "corvo_do_pantano", "vulto_da_floresta",
    "sapo_venenoso", "espirito_da_nevoa", "druida_corrompido", "ogro_de_lama",
}
FASE_LUCIFER = 151
LIMIAR_LUCIFER = 0.5
# swarm = enxame (Inseto-Carne), grabber = agarrador (Raiz-Subterranea),
# ambush = emboscada (Cobra da Floresta); controller/explosive ficam
# disponiveis para os estagios 2-5, ainda sem ficha.
ARQUETIPOS = {"melee", "ranged", "fast", "tank", "controller", "explosive",
              "support", "swarm", "grabber", "ambush"}
ARQUETIPOS_CONTROLE_SUPORTE = {"controller", "support", "swarm"}
TELEGRAFIA_MINIMA_S = 0.45       # 03, principio 5
TELEGRAFIA_PESADA_MINIMA_S = 0.75
MAX_ATIVOS_TETO = 5              # 03, principio 4 (tabela da fatia usa no maximo 4)
MAX_CONTROLE_SUPORTE_SIMULTANEOS = 1  # fatia: no max. 1 Inseto-Carne ou Espirito por vez

# HP e limiares dos 16 chefoes calculados em hits x HP (PR 13, secoes
# 4.2/9.1): HP = tempo de luta alvo x uptime x DPS de contato x mult.
# Recalibrar pos-playtest = atualizar chefoes.csv e esta tabela juntos,
# mexendo so no HP (nunca HP e dano do heroi na mesma iteracao).
# id: (hp_max, limiares_fase)
CHEFOES_HP_LIMIARES = {
    "guardiao_da_floresta": (850, [0.65, 0.35]),
    "corpo_apodrecido_do_pantano": (1200, [0.65, 0.35]),
    "senhor_da_floresta": (1500, [0.65, 0.35]),
    "demonio_da_miragem": (1800, [0.65, 0.35]),
    "serpente_do_deserto": (2150, [0.65, 0.35]),
    "sultao_das_areias": (2550, [0.65, 0.35]),
    "gargula_suprema": (2800, [0.65, 0.35]),
    "cavaleiro_amaldicoado": (3250, [0.65, 0.35]),
    "senhor_do_castelo": (3650, [0.65, 0.35]),
    "guardiao_da_lava": (3550, [0.65, 0.35]),
    "demonio_do_abismo": (4050, [0.65, 0.35]),
    "senhor_do_submundo": (5100, [0.65, 0.35]),
    "anjo_caido": (5450, [0.65, 0.35]),
    "besta_primordial": (6100, [0.65, 0.35]),
    "dracula": (7350, [0.5]),   # duas formas: 3400 + 3950
    "lucifer": (8400, [0.5]),   # duas formas: 3800 + 4600
}
# HP ja calculado dos 2 lacaios do Estagio 1 fora da fatia (PR 13, 9.2)
INIMIGOS_HP_CALCULADO = {"musgo_corpo": 130, "cobra_da_floresta": 40}
# Multi-tick dos Slots/Ultimate do Alaric (PR 13, secao 2.2)
HITS_CONTADOS_TRAVADOS = {
    "alaric_slot_1_corte_giratorio": 4,
    "alaric_slot_2_investida_aprimorada": 2,
    "alaric_slot_4_ultimate": 8,
}
POCAO_MENOR_PCT = 0.35  # fracao do HP maximo (PR 13, secao 5)
