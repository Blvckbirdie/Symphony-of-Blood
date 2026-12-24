#!/usr/bin/env python3
"""Verificacoes da proposta alem da fatia (alem do validador do pacote).
Exit 0 = tudo fecha. Uso: python3 verificar_proposta.py"""
import csv, sys
from collections import Counter, defaultdict
from pathlib import Path
D = Path(__file__).resolve().parent / "dados"
def ler(n):
    with open(D/n, encoding="utf-8") as f: return list(csv.DictReader(f))
falhas = []
def checa(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond: falhas.append(msg)

herois, inimigos, chefoes = ler("herois.csv"), ler("inimigos.csv"), ler("chefoes.csv")
fases, ondas, ataques, prog = ler("fases.csv"), ler("fase_ondas.csv"), ler("ataques.csv"), ler("progressao.csv")

checa(len(herois)==5 and all(h["hp_max"] for h in herois), "herois 5/5 com numeros")
checa(len(inimigos)==45 and all(i["hp_max"] and i["arquetipo"] and i["fase_introducao"] for i in inimigos),
      "lacaios 45/45 com arquetipo/estreia/HP")
checa(Counter(i["estagio"] for i in inimigos)==Counter({str(e):9 for e in range(1,6)}),
      "9 lacaios por estagio")
checa(len(chefoes)==16 and all(c["hp_max"] and c["limiares_fase"] for c in chefoes),
      "chefoes 16/16 com HP/limiares")
checa([int(c["fase"]) for c in chefoes]==[10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,151],
      "chefoes nas fases 10..150/151")
checa(len(fases)==151 and [int(f["numero"]) for f in fases]==list(range(1,152)),
      "fases 151/151 contiguas")
checa(len({f["cenario_id"] for f in fases})==10, "10 cenarios (2/estagio)")
for e in range(1,6):
    cens = {f["cenario_id"] for f in fases if int(f["estagio"])==e}
    checa(len(cens)==2, f"estagio {e}: 2 cenarios {sorted(cens)}")
checa(all(f["checkpoints"] for f in fases), "checkpoints em 151/151")
boss_fases = {int(c["fase"]):c["id"] for c in chefoes}
checa(all(f["chefao_id"]==boss_fases.get(int(f["numero"]),"") for f in fases),
      "chefao_id so nas fases de chefao, casando com chefoes.csv")
soma = defaultdict(int)
for o in ondas: soma[int(o["fase_numero"])] += int(o["quantidade"])
ruins = [f["numero"] for f in fases if not f["chefao_id"]
         and soma[int(f["numero"])] != int(f["inimigos_total_esperado"])]
checa(not ruins, f"ondas somam o total esperado em toda fase comum (ruins={ruins})")
intro = {i["id"]:int(i["fase_introducao"]) for i in inimigos}
checa(all(int(o["fase_numero"])>=intro[o["inimigo_id"]] for o in ondas),
      "nenhum lacaio antes da estreia")
checa(len(prog)==16 and float(prog[-1]["dano_mult"])==3.65, "progressao 16 marcos ate x3.65")
# envelope DPS dos herois: rotacao do calculo-hits-hp apendice A, por heroi
def dps(hid):
    atk = {a["tipo"]:a for a in ataques if a["dono_id"]==hid}
    ordem = ["neutro_1","neutro_2","neutro_3","frente","neutro_1","neutro_2",
             "neutro_3","baixo","cima"]
    basicos = [(float(atk[t]["dano"]),float(atk[t]["tempo_total_s"]),
                3 if t.startswith("neutro") else 4,int(atk[t]["hits_contados"]),
                int(atk[t]["hitstop_ms"])/1000) for t in ordem]
    slots = []
    for t in ("slot_1","slot_2","slot_3"):
        a=atk[t]; slots.append((t,float(a["dano"]),float(a["tempo_total_s"]),
            int(a["hits_contados"]),float(a["cooldown_s"]),float(a["custo_aura"]),
            int(a["hitstop_ms"])/1000))
    ult = atk["slot_4"]
    t=dmg=hits=aura=0.0; cd={s[0]:0 for s in slots}; i=0
    while t<600:
        if aura>=100:
            d,dt,h,hs = float(ult["dano"]),float(ult["tempo_total_s"]),int(ult["hits_contados"]),int(ult["hitstop_ms"])/1000
            aura-=100
        else:
            cand=[s for s in slots if t>=cd[s[0]] and aura>=s[5]]
            if cand:
                nome,d,dt,h,cdur,custo,hs = cand[0]; cd[nome]=t+cdur; aura-=custo
            else:
                d,dt,g,h,hs = basicos[i%9]; i+=1; aura+=g
        t+=dt+hs; dmg+=d; hits+=h
    return dmg/t, hits/t
base,_ = dps("alaric")
for h in herois:
    d,hs = dps(h["id"]); desvio=(d/base-1)*100
    checa(abs(desvio)<=8, f"DPS {h['id']}: {d:.1f} ({desvio:+.1f}% vs Alaric, {hs:.2f} hits/s) dentro de +-8%")
pend = sum(1 for rows in (herois,inimigos,chefoes,fases,ataques)
           for r in rows if "PENDENTE" in r.get("nota","") or "PENDENTE" in r.get("nome_exibicao","")
           or "PENDENTE" in r.get("recompensa",""))
print(f"linhas com PENDENTE explicito: {pend}")
print("RESULTADO:", "FALHOU "+str(falhas) if falhas else "tudo fecha")
sys.exit(1 if falhas else 0)
