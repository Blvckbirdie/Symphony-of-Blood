#!/usr/bin/env python3
"""Valida a economia do Blood Song (decisao sob delegacao, 2026-12-24).
Le fases.csv de dados-alem-da-fatia e confere ganhos x gastos da campanha.
Uso: python3 validar_economia.py [caminho/fases.csv]"""
import csv, pathlib, sys
fases_csv = sys.argv[1] if len(sys.argv) > 1 else str(
    pathlib.Path.home()/"workspace/blood-song/dados-alem-da-fatia/dados/fases.csv")
fases = list(csv.DictReader(open(fases_csv, encoding="utf-8")))
assert len(fases) == 151, len(fases)

VALOR_MEDIO = {1:5, 2:7, 3:10, 4:13, 5:17}   # essencia media/lacaio (mix de arquetipos)
BONUS_FASE  = {1:40, 2:60, 3:85, 4:115, 5:150}
ESS_CHEFAO  = {1:250, 2:400, 3:600, 4:850, 5:1200}
PRECO_MENOR = {1:25, 2:40, 3:60, 4:85, 5:115}
PRECO_MAIOR = {1:55, 2:90, 3:135, 4:190, 5:260}

ganhos = {e:0 for e in range(1,6)}
for r in fases:
    e, n = int(r["estagio"]), int(r["inimigos_total_esperado"] or 0)
    if r["chefao_id"]:
        ganhos[e] += ESS_CHEFAO[e] + (600 if int(r["numero"]) in (150,151) else 0)
    else:
        ganhos[e] += n*VALOR_MEDIO[e] + BONUS_FASE[e]

# gastos fixos (comprar tudo): bolsa, potencia de slots, ultimate, variantes
fixos = {"bolsa_3":600, "bolsa_4":1800,
         "slot_pot_I_IV":800+1500+2400+3800,
         "ultimate_1.2_a_1.8":1000+1800+3000+4500,
         "variantes_15":3*(300+450+650+900+1200)}
# consumo estimado de pocoes: 0,8 menor + 0,15 maior por fase comum;
# 2 menores + 0,5 maior por chefao
pocoes = 0.0
for r in fases:
    e = int(r["estagio"])
    if r["chefao_id"]: pocoes += 2*PRECO_MENOR[e] + 0.5*PRECO_MAIOR[e]
    else:              pocoes += 0.8*PRECO_MENOR[e] + 0.15*PRECO_MAIOR[e]

total_ganho, total_fixo = sum(ganhos.values()), sum(fixos.values())
total_gasto = total_fixo + pocoes
print("ganhos por estagio:", ganhos, "total", total_ganho)
print("gastos fixos (tudo):", fixos, "total", total_fixo)
print(f"pocoes (consumo estimado): {pocoes:.0f}")
print(f"gasto total comprando tudo: {total_gasto:.0f} | sobra: {total_ganho-total_gasto:.0f} "
      f"({100*(total_ganho-total_gasto)/total_ganho:.1f}% dos ganhos)")
# anti-farm: replay rende 25% (fase) / 10% (chefao, sem fragmento)
print("replay fase E5 tipica:", round(0.25*(22*17+150)), "essencia (~4 min) vs fase nova E5:", 22*17+150)
assert total_gasto < total_ganho, "economia negativa comprando tudo"
assert 0.05 < (total_ganho-total_gasto)/total_ganho < 0.30, "sobra fora da banda 5-30%"
print("OK: campanha paga tudo com sobra na banda; farm nao e necessario nem eficiente.")
