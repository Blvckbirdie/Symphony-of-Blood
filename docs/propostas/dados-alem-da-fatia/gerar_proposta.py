#!/usr/bin/env python3
"""Gera a proposta de dados alem da fatia a partir de ../migracao-csv/dados.

Regras: canon/ficha/hits-x-HP entram citados na nota; todo numero novo e
PROPOSTA (status parcial); lacuna de autor fica PENDENTE explicito.
Deterministico, so stdlib. Uso: python3 gerar_proposta.py
"""
import csv, math
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGEM = AQUI.parent / "migracao-csv" / "dados"
DESTINO = AQUI / "dados"

def ler(nome):
    with open(ORIGEM / nome, newline="", encoding="utf-8") as f:
        r = list(csv.DictReader(f)); cols = list(r[0].keys())
    return cols, r

def escrever(nome, cols, rows):
    DESTINO.mkdir(exist_ok=True)
    with open(DESTINO / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    print(nome, len(rows))

# ---------- herois ----------
cols, herois = ler("herois.csv")
cols = cols[:-2] + ["arma_principal", "pocao_cura_menor_pct",
                    "pocao_cura_maior_pct"] + cols[-2:]
# hp/vel/pulo/esquiva: PROPOSTA dentro do envelope DPS +-8% (calculo-hits-hp 5)
proposta_heroi = {
 "alaric":   dict(arma="espada longa e fina"),
 "roderick": dict(arma="dois machados pequenos de mao e magia (gelo)",
   hp_max=95, velocidade_corrida_ms=5.6, altura_pulo_m=2.4, tempo_apice_pulo_s=0.38,
   esquiva_distancia_m=3.4, esquiva_duracao_s=0.26, esquiva_invulneravel_s=0.22,
   esquiva_cooldown_s=0.6),
 "morgana":  dict(arma="espada, magia e chicote",
   hp_max=90, velocidade_corrida_ms=5.2, altura_pulo_m=2.5, tempo_apice_pulo_s=0.39,
   esquiva_distancia_m=3.2, esquiva_duracao_s=0.28, esquiva_invulneravel_s=0.22,
   esquiva_cooldown_s=0.65),
 "calenor":  dict(arma="espada, arco e flecha e poderes magicos",
   hp_max=85, velocidade_corrida_ms=5.8, altura_pulo_m=2.7, tempo_apice_pulo_s=0.41,
   esquiva_distancia_m=3.6, esquiva_duracao_s=0.25, esquiva_invulneravel_s=0.22,
   esquiva_cooldown_s=0.55),
 "borin":    dict(arma="machado pesado",
   hp_max=130, velocidade_corrida_ms=4.6, altura_pulo_m=2.0, tempo_apice_pulo_s=0.34,
   esquiva_distancia_m=2.8, esquiva_duracao_s=0.32, esquiva_invulneravel_s=0.22,
   esquiva_cooldown_s=0.8),
}
base = herois[0]
for h in herois:
    p = proposta_heroi[h["id"]]
    h["arma_principal"] = p["arma"] + " (canon: fichas-personagens.md)"
    h["pocao_cura_menor_pct"] = "0.35"   # decisao calculada hits-x-HP 5
    h["pocao_cura_maior_pct"] = "0.70"   # PROPOSTA hits-x-HP 5
    if h["id"] == "alaric":
        h["nota"] += "; pocao menor 35% do HP max (decisao calculada hits-x-HP); decay de combo rejeitado pelo calculo"
        continue
    for k in ("aura_max","aura_por_golpe_basico","aura_por_golpe_direcional",
              "aura_ao_receber_dano","aura_ao_morrer","janela_combo_s"):
        h[k] = base[k]
    for k, v in p.items():
        if k != "arma": h[k] = v
    h["pocao_cura_menor_hp"] = round(0.35 * p["hp_max"])
    h["status"] = "parcial"
    h["nota"] = ("PROPOSTA numerica (envelope DPS +-8% do Alaric, calculo-hits-hp 5); "
                 "arma/aura canon; PENDENTE: entrada narrativa/fase de desbloqueio, "
                 "kit aprovado pelo autor, frame data, cena_visual, playtest")
escrever("herois.csv", cols, herois)

# ---------- inimigos ----------
cols_i, inimigos = ler("inimigos.csv")
# arquetipo a partir do traco da ficha (PROPOSTA); tier define hits-alvo
# tier: comum 4 hits, rapido/distancia 3, suporte/controle 7, elite 13
# HP = hits x 9.1 x mult meio do estagio (calculo-hits-hp 4.3)
MULT = {1:1.0, 2:1.55, 3:2.10, 4:2.70, 5:3.35}
HP_HEROI_MEIO = {1:110, 2:145, 3:180, 4:215, 5:250}  # progressao hits-x-HP 5
ARQ = {  # id: (arquetipo, tier, velocidade, cooldown, telegrafia, aura, dano_pct)
 "musgo_corpo": ("tank","elite",1.4,3.0,0.8,8,0.16),
 "cobra_da_floresta": ("ambush","rapido",4.5,2.4,0.5,5,0.09),
 "ilusao_desfeita": ("controller","suporte",3.0,3.5,0.6,8,0.07),
 "areia_viva": ("grabber","suporte",0.0,3.0,0.6,7,0.08),
 "esqueleto_do_deserto": ("melee","comum",3.2,1.6,0.5,5,0.07),
 "vento_cortante": ("fast","rapido",6.0,2.2,0.5,6,0.08),
 "escorpiao_gigante": ("melee","comum",3.4,2.0,0.6,6,0.09),
 "estatua_acordada": ("tank","elite",1.3,3.2,0.85,9,0.16),
 "miragem_falsa": ("support","suporte",3.0,4.0,0.6,8,0.05),
 "serpente_de_areia": ("ambush","comum",4.2,2.4,0.6,7,0.10),
 "guardiao_das_ruinas": ("tank","elite",1.6,3.0,0.8,10,0.16),
 "cavaleiro_de_pedra": ("tank","elite",1.8,3.0,0.8,10,0.16),
 "fantasma_do_corredor": ("fast","rapido",5.5,2.4,0.5,7,0.08),
 "servo_amaldicoado": ("melee","comum",3.2,1.6,0.5,6,0.07),
 "gargula_viva": ("fast","comum",5.0,2.2,0.55,7,0.09),
 "sombra_do_castelo": ("ambush","rapido",4.8,2.4,0.5,7,0.09),
 "soldado_corrompido": ("melee","comum",3.4,1.5,0.5,6,0.07),
 "tocha_viva": ("ranged","rapido",2.6,2.4,0.55,7,0.08),
 "escudeiro_de_ferro": ("tank","elite",1.7,3.0,0.8,10,0.14),
 "eco_do_castelo": ("ranged","suporte",3.0,3.2,0.6,9,0.08),
 "diabrete_de_lava": ("fast","rapido",5.8,1.8,0.45,7,0.07),
 "rocha_vulcanica_viva": ("tank","elite",1.4,3.2,0.85,11,0.16),
 "demonio_menor": ("melee","comum",3.8,1.4,0.5,8,0.08),
 "fumaca_toxica": ("controller","suporte",2.2,3.5,0.6,9,0.07),
 "criatura_de_lava": ("melee","comum",2.8,2.0,0.65,9,0.10),
 "esqueleto_de_fogo": ("melee","comum",3.4,1.6,0.5,8,0.08),
 "sussurro_do_abismo": ("support","suporte",2.8,3.8,0.6,10,0.07),
 "golem_de_cinzas": ("tank","elite",1.5,3.2,0.85,12,0.16),
 "veu_de_fumaca": ("ambush","rapido",4.6,2.4,0.5,9,0.09),
 "sombra_primordial": ("fast","comum",5.2,2.0,0.5,10,0.10),
 "corrupcao_viva": ("controller","suporte",2.4,3.5,0.65,11,0.08),
 "guardiao_do_nucleo": ("tank","elite",1.6,3.2,0.85,14,0.16),
 "espirito_caido": ("support","suporte",3.0,3.8,0.6,11,0.08),
 "criatura_do_vazio": ("ranged","comum",3.2,2.4,0.6,11,0.09),
 "demonio_maior": ("melee","elite",3.2,2.2,0.8,14,0.15),
 "fragmento_do_mal": ("fast","rapido",5.5,1.8,0.45,10,0.08),
 "alma_torturada": ("fast","rapido",5.0,2.2,0.5,10,0.08),
 "criatura_da_ruina": ("tank","elite",1.9,3.0,0.8,14,0.16),
}
HITS = {"comum":4, "rapido":3, "suporte":7, "elite":13}
INTRO = {"musgo_corpo":12, "cobra_da_floresta":15}  # 11-30 canon; 14-16 proposta 02
for est, inicio in ((2,31),(3,61),(4,91),(5,121)):
    ids = [i["id"] for i in inimigos if int(i["estagio"])==est]
    for j, iid in enumerate(ids):
        INTRO[iid] = inicio + 2*j  # PROPOSTA: 1 estreia a cada 2 fases
dano_inimigo = {}
for i in inimigos:
    if i["id"] not in ARQ: continue
    arq, tier, vel, cd, tele, aura, pct = ARQ[i["id"]]
    est = int(i["estagio"])
    i["arquetipo"] = arq; i["fase_introducao"] = INTRO[i["id"]]
    i["status"] = "parcial"
    if i["id"] == "musgo_corpo": i["hp_max"] = 130   # calculo-hits-hp 4.3
    elif i["id"] == "cobra_da_floresta": i["hp_max"] = 40
    else: i["hp_max"] = round(HITS[tier]*9.1*MULT[est])
    i["velocidade_ms"] = vel; i["alcance_percepcao_m"] = 10 if arq!="ambush" else 6
    i["cooldown_ataque_s"] = cd; i["telegrafia_s"] = tele
    i["aura_recompensa"] = aura; i["peso_pressao"] = 2 if tier=="elite" else 1
    dano_inimigo[i["id"]] = max(1, round(pct*HP_HEROI_MEIO[est]))
    i["nota"] = (f"PROPOSTA: arquetipo/tier do traco da ficha; HP {HITS[tier]} hits "
                 f"(faixa calculo-hits-hp 4.3, mult {MULT[est]}); estreia fase "
                 f"{INTRO[i['id']]} proposta; PENDENTE: comportamento detalhado, "
                 f"frame data, cena, playtest")
escrever("inimigos.csv", cols_i, inimigos)

# ---------- chefoes ----------
cols_c, chefoes = ler("chefoes.csv")
# fase: (hp, limiares, invocacao, tempo_alvo, hits) calculo-hits-hp 4.2/9.1
BOSS = {
 10:(850,"0.65|0.35",("galho_vivo",2,4,1.8),95,94),
 20:(1200,"0.65|0.35",None,115,118), 30:(1500,"0.65|0.35",None,135,132),
 40:(1800,"0.65|0.35",None,140,142), 50:(2150,"0.65|0.35",None,150,153),
 60:(2550,"0.65|0.35",None,165,163), 70:(2800,"0.65|0.35",None,165,162),
 80:(3250,"0.65|0.35",None,175,172), 90:(3650,"0.65|0.35",None,185,176),
 100:(3550,"0.65|0.35",("diabrete_de_lava",2,4,1.8),185,178),
 110:(4050,"0.65|0.35",("sussurro_do_abismo",2,4,1.8),190,175),
 120:(5100,"0.65|0.35",None,205,195),
 130:(5450,"0.65|0.35",("espirito_caido",2,4,1.8),210,195),
 140:(6100,"0.65|0.35",None,215,205),
 150:(7350,"0.5",None,235,231), 151:(8400,"0.5",None,265,253),
}
for c in chefoes:
    hp, lim, inv, tempo, hits = BOSS[int(c["fase"])]
    c["hp_max"] = hp; c["limiares_fase"] = lim
    if inv:
        c["invocacao_inimigo_id"], c["invocacao_max_simultaneos"], \
        c["invocacao_max_total"], c["janela_pos_invocacao_s"] = inv
    extra = {150:"; formas 3400+3950 (proposta calculo-hits-hp)",
             151:"; formas 3800 humana+4600 demonio (proposta calculo-hits-hp)",
             140:"; sem invocacao: luta sozinha (ficha 140 proposta)"}.get(int(c["fase"]),"")
    if c["id"] == "guardiao_da_floresta":
        c["nota"] = ("HP 650->850 decisao calculada hits-x-HP (delegacao do autor); "
                     f"luta alvo {tempo}s ~{hits} hits; limiares 65/35 e invocacao "
                     "galho_vivo <=2/<=4 canon; sem fraqueza")
    else:
        c["status"] = "parcial"
        ficha = ("ficha proposta PR #11" if int(c["fase"]) in (100,110,130,140)
                 else "PENDENTE: ficha mecanica do autor/agentes")
        c["nota"] = (f"PROPOSTA: HP/limiares do calculo hits-x-HP (luta alvo {tempo}s, "
                     f"~{hits} hits); {ficha}; PENDENTE: golpes finais, fraqueza por "
                     f"aura, cena, playtest{extra}")
escrever("chefoes.csv", cols_c, chefoes)

# ---------- progressao ----------
prog = [(10,1.00,100,35,2),(20,1.12,108,38,2),(30,1.25,118,41,2),
 (40,1.40,128,45,2),(50,1.55,140,49,2),(60,1.72,152,53,2),
 (70,1.90,165,58,2),(80,2.08,178,62,2),(90,2.28,192,67,2),
 (100,2.50,205,72,2),(110,2.68,215,75,2),(120,2.88,228,80,2),
 (130,3.08,240,84,3),(140,3.28,248,87,3),(150,3.50,255,89,3),
 (151,3.65,260,91,3)]
escrever("progressao.csv",
 ["fase","dano_mult","hp_max_heroi","pocao_cura_menor_hp",
  "pocoes_minimas_chefao","status","nota"],
 [dict(fase=f,dano_mult=m,hp_max_heroi=hp,pocao_cura_menor_hp=p,
       pocoes_minimas_chefao=n,status="parcial",
       nota="PROPOSTA calculo-hits-hp 5/9.4; interpolar linear entre marcos; "
            "PENDENTE: mecanismo (fragmentos/equipamento/nivel) decisao do autor")
  for f,m,hp,p,n in prog])
hp_heroi_fase = {f:hp for f,m,hp,p,n in prog}

# ---------- ataques ----------
cols_a, ataques = ler("ataques.csv")
cols_a = cols_a[:8] + ["hits_contados","hitstop_ms"] + cols_a[8:]
HITS_ALARIC = {"slot_1":(4,90),"slot_2":(2,90),"slot_3":(1,60),"slot_4":(8,140),
 "neutro_1":(1,35),"neutro_2":(1,35),"neutro_3":(1,60),"cima":(1,60),
 "frente":(1,60),"baixo":(1,90)}
for a in ataques:
    if a["dono_tipo"]=="heroi":
        a["hits_contados"], a["hitstop_ms"] = HITS_ALARIC[a["tipo"]]
    else:
        a["hits_contados"] = 0 if a["efeito_tipo"]=="cura" else 1
        a["hitstop_ms"] = ""
# kits dos 4 herois: escala dano/tempo do Alaric (envelope +-8%)
ESCALA = {"roderick":(0.88,0.85,"Azul"),"morgana":(0.97,0.95,"Roxa"),
          "calenor":(0.82,0.80,"Verde"),"borin":(1.30,1.25,"Amarela")}
NOMES = {
 "roderick":["Machado Direito","Machado Esquerdo","Cruz de Machados","Machado Ascendente","Arremesso Curto","Impacto Duplo","Redemoinho de Machados","Investida Glacial","Machado de Gelo","Ultimate de Aura Azul"],
 "morgana":["Corte de Espada","Chicote Curto","Corte e Chicote","Chicote Ascendente","Chicote Longo","Esmagamento Arcano","Danca do Chicote","Passo Espectral","Projétil Roxo","Ultimate de Aura Roxa"],
 "calenor":["Corte Leve","Flecha Curta","Corte e Flecha","Flecha Ascendente","Investida Elfica","Chuva Baixa","Giro de Lamina","Salto do Arco","Flecha Verde","Ultimate de Aura Verde"],
 "borin":["Golpe de Machado","Golpe Reverso","Golpe Pesado","Machado Ascendente","Investida de Pedra","Esmagamento de Pedra","Giro Pesado","Carga do Anao","Fragmento Amarelo","Ultimate de Aura Amarela"],
}
alaric_atk = [a for a in ataques if a["dono_id"]=="alaric"]
for hid,(fd,ft,_) in ESCALA.items():
    for base_a, nome in zip(alaric_atk, NOMES[hid]):
        a = dict(base_a)
        a["id"] = hid + base_a["id"][len("alaric"):]
        a["dono_id"] = hid; a["nome_exibicao"] = nome; a["status"] = "parcial"
        a["fase_desbloqueio"] = ""  # PENDENTE entrada narrativa
        if a["tipo"] != "slot_4":
            a["dano"] = max(1, round(float(base_a["dano"])*fd))
        a["tempo_total_s"] = round(float(base_a["tempo_total_s"])*ft,2)
        a["nota"] = (f"PROPOSTA de kit: dano x{fd} tempo x{ft} vs Alaric "
                     "(envelope DPS +-8% calculo-hits-hp 5; Borin lento/pesado e "
                     "Calenor rapido/leve); PENDENTE: nome/golpe aprovado, fase de "
                     "desbloqueio, frame data, VFX/SFX, playtest")
        ataques.append(a)
# ataque principal de cada lacaio novo
for i in inimigos:
    if i["id"] not in ARQ: continue
    arq, tier = ARQ[i["id"]][0], ARQ[i["id"]][1]
    ataques.append(dict(id=i["id"]+"_principal", dono_tipo="inimigo", dono_id=i["id"],
      nome_exibicao="Ataque Principal (PENDENTE nome)", tipo="principal",
      status="parcial", fase_desbloqueio="", dano=dano_inimigo[i["id"]],
      hits_contados=1, hitstop_ms="", tempo_total_s="", inicio_janela_ativa_s="",
      duracao_janela_ativa_s="", knockback_x="", knockback_y="", atordoamento_s="",
      custo_aura=0, cooldown_s=ARQ[i["id"]][3], telegrafia_s=ARQ[i["id"]][4],
      pesado="true" if tier=="elite" else "false", efeito_tipo="nenhum",
      efeito_valor="", efeito_duracao_s="", vfx_cena="", sfx="",
      nota=(f"PROPOSTA: dano {round(ARQ[i['id']][6]*100)}% do HP do heroi da epoca "
            "(calculo-hits-hp 5); PENDENTE: nome, mecanica detalhada, frame data, VFX/SFX")))
# golpes de chefao (leve 11% / pesado 20% do HP do heroi na fase)
for c in chefoes:
    if c["id"]=="guardiao_da_floresta": continue
    hp_h = hp_heroi_fase[int(c["fase"])]
    for sufixo,nome,pct,tele,pesado,cd in (
        ("leve","Golpe Leve (PENDENTE nome)",0.11,0.6,"false",2.5),
        ("pesado","Golpe Pesado (PENDENTE nome)",0.20,0.9,"true",4.0)):
        ataques.append(dict(id=f"{c['id']}_{sufixo}", dono_tipo="chefao",
          dono_id=c["id"], nome_exibicao=nome, tipo="principal" if sufixo=="leve" else "secundario",
          status="parcial", fase_desbloqueio="", dano=round(pct*hp_h),
          hits_contados=1, hitstop_ms="", tempo_total_s="", inicio_janela_ativa_s="",
          duracao_janela_ativa_s="", knockback_x="", knockback_y="", atordoamento_s="",
          custo_aura=0, cooldown_s=cd, telegrafia_s=tele, pesado=pesado,
          efeito_tipo="nenhum", efeito_valor="", efeito_duracao_s="", vfx_cena="", sfx="",
          nota=(f"PROPOSTA: dano {round(pct*100)}% do HP do heroi na fase {c['fase']} "
                "(calculo-hits-hp 5; assinatura max 25%); PENDENTE: nome/mecanica da "
                "ficha, frame data, VFX/SFX")))
escrever("ataques.csv", cols_a, ataques)

# ---------- fases + ondas ----------
cols_f, fases = ler("fases.csv")
cols_f = cols_f[:-1] + ["cenario_id","checkpoints"] + cols_f[-1:]
_, ondas = ler("fase_ondas.csv")
CEN = [(1,15,"floresta_densa"),(16,30,"pantano"),(31,45,"deserto_de_miragem"),
 (46,60,"ruinas_do_deserto"),(61,75,"exterior_muralhas_castelo"),
 (76,90,"interior_do_castelo"),(91,105,"campos_de_lava"),
 (106,120,"cavernas_de_cinzas"),(121,140,"nucleo_externo"),
 (141,151,"trono_ou_abismo")]
def cenario(n): return next(c for a,b,c in CEN if a<=n<=b)
def estagio(n): return 1 if n<=30 else 2 if n<=60 else 3 if n<=90 else 4 if n<=120 else 5
boss_por_fase = {int(c["fase"]):c for c in chefoes}
intro_por_fase = {}
for i in inimigos:
    if i.get("fase_introducao"): intro_por_fase.setdefault(int(i["fase_introducao"]),[]).append(i["id"])
for f in fases:
    n = int(f["numero"]); f["cenario_id"] = cenario(n)
    f["checkpoints"] = "antes_da_arena" if n==10 else "inicio|meio|antes_arena_final"
    if n==10:
        f["duracao_alvo_min_s"], f["duracao_alvo_max_s"] = 120, 210  # hits-x-HP 9.5
        f["nota"] += "; duracao 120-210 proposta calculo-hits-hp 9.5; cenario/checkpoint proposta"
    else:
        f["nota"] = (f.get("nota")+" " if f.get("nota") else "") + \
            "cenario/checkpoints: PROPOSTA (corte floresta/pantano a aprovar)"
por_estagio = {e:[i for i in inimigos if int(i["estagio"])==e] for e in range(1,6)}
for n in range(11,152):
    est = estagio(n); boss = boss_por_fase.get(n)
    if boss:
        tempo = BOSS[n][3]
        fases.append(dict(numero=n,id=f"fase_{n:03d}",nome_exibicao=boss["nome_exibicao"],
          estagio=est,status="parcial",duracao_alvo_min_s=tempo+30,
          duracao_alvo_max_s=tempo+90,max_ativos=4 if n>=100 else 3,
          inimigos_total_esperado=1,novidade_golpe="",
          novidade_inimigo_id=";".join(intro_por_fase.get(n,[])),
          chefao_id=boss["id"],recompensa="PENDENTE - recompensa/progressao",
          ondas_status="parcial",cenario_id=cenario(n),
          checkpoints="antes_da_arena" + ("|entre_formas_reposicao_1_pocao_PROPOSTA" if n in (150,151) else ""),
          nota=(f"chefao canon na fase {n}; duracao = luta alvo {tempo}s + entrada "
                "(calculo-hits-hp); invocacao nao e onda fixa; PENDENTE: arena, "
                "recompensa, titulo da fase")))
        continue
    # encontros por faixa: total escala com estagio/posicao; ondas respeitam
    # pressao (peso) e teto de 1 controle/suporte simultaneo
    pos = (n-1) % 30
    total = 12 + 2*(est-1) + pos//6          # 12..24
    max_ativos = 4 if est<=2 else 5           # proposta 02 d.8
    disponiveis = [i for i in por_estagio[est]
                   if i.get("fase_introducao") and int(i["fase_introducao"])<=n]
    if est>1 and len(disponiveis)<3:          # inicio de estagio: reforco anterior
        disponiveis += por_estagio[est-1][-3:]
    restante, ordem, idx = total, 0, n
    while restante>0:
        ordem += 1; pressao = 0; controle = 0; grupo = []
        while restante>0 and pressao<max_ativos:
            i = disponiveis[idx % len(disponiveis)]; idx += 1
            peso = int(i["peso_pressao"] or 1)
            eh_ctrl = i["arquetipo"] in ("controller","support","swarm")
            if pressao+peso>max_ativos or (eh_ctrl and controle>=1): continue
            qtd = min(restante, max_ativos-pressao, 3)
            if peso==2: qtd = 1
            if eh_ctrl: qtd = 1; controle += 1
            grupo.append((i["id"],qtd)); pressao += peso*qtd; restante -= qtd
            if len(grupo)>=3: break
        for iid,qtd in grupo:
            ondas.append(dict(fase_numero=n,ordem=ordem,arena=f"arena_{ordem}",
              inimigo_id=iid,quantidade=qtd,ponto_spawn="",hp_override="",
              nota="PROPOSTA de encontro por faixa; PENDENTE: layout/spawn da cena"))
    fases.append(dict(numero=n,id=f"fase_{n:03d}",
      nome_exibicao=f"PENDENTE - titulo fase {n}",estagio=est,status="parcial",
      duracao_alvo_min_s=180+30*((pos//10)),duracao_alvo_max_s=240+30*((pos//10)),
      max_ativos=max_ativos,inimigos_total_esperado=total,novidade_golpe="",
      novidade_inimigo_id=";".join(intro_por_fase.get(n,[])),chefao_id="",
      recompensa="PENDENTE - recompensa/progressao",ondas_status="parcial",
      cenario_id=cenario(n),checkpoints="inicio|meio|antes_arena_final",
      nota=("PROPOSTA de estrutura: cenario (2/estagio canon, corte proposto), "
            "encontros por faixa com lacaios ja introduzidos, checkpoints e "
            "duracao 3-5min; PENDENTE: titulo, layout, recompensa, novidade de golpe")))
fases.sort(key=lambda f:int(f["numero"]))
# novidade_inimigo_id com ';' quebraria referencia: manter so o primeiro
for f in fases:
    if ";" in str(f.get("novidade_inimigo_id","")):
        f["novidade_inimigo_id"] = f["novidade_inimigo_id"].split(";")[0]
escrever("fases.csv", cols_f, fases)
cols_o = list(ondas[0].keys())
escrever("fase_ondas.csv", cols_o, ondas)
print("OK")
