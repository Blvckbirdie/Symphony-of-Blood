#!/usr/bin/env python3
"""Animação Lab — protótipo do software de animação de combate do Blood Song.

Python puro, sem dependências. Três modelos + validador:

1. Matriz de golpes (dados/matriz_golpes.json): 5 heróis x contextos.
   Validador garante completude (nenhum contexto vazio) e singularidade
   (nenhum nome nem assinatura de movimento repetidos entre heróis).
2. Dano localizado: força + ângulo + ponto de impacto -> região do corpo,
   tipo/severidade da ferida, sangramento, hitstop e knockback.
3. Simulador de combo: janela travada de 1,6 s, decay e regras anti-quebra
   para sustentar combos de 200-300 hits.

Uso:
    python3 animacao_lab.py validar
    python3 animacao_lab.py dano --forca 70 --angulo 35 --x 0.2 --y 0.72
    python3 animacao_lab.py combo --hits 300
    python3 animacao_lab.py movimento --heroi borin
"""
import argparse
import json
import math
import pathlib
import random
import sys

AQUI = pathlib.Path(__file__).resolve().parent
DADOS = AQUI / "dados"
JANELA_COMBO_S = 1.6  # valor canônico travado (docs/decisoes.md)


def carregar_json(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- matriz
def validar_matriz(matriz):
    """Retorna lista de erros (vazia = matriz válida)."""
    erros = []
    contextos = set(matriz["contextos"])
    nomes, assinaturas = {}, {}
    for hid, heroi in matriz["herois"].items():
        golpes = heroi.get("golpes", {})
        for ctx in sorted(contextos - set(golpes)):
            erros.append(f"{hid}: contexto vazio: {ctx}")
        for ctx in sorted(set(golpes) - contextos):
            erros.append(f"{hid}: contexto desconhecido: {ctx}")
        for ctx, golpe in golpes.items():
            for campo in ("nome", "descricao", "assinatura"):
                if not str(golpe.get(campo, "")).strip():
                    erros.append(f"{hid}/{ctx}: campo vazio: {campo}")
            nome = golpe.get("nome", "").strip().lower()
            if nome in nomes:
                erros.append(f"nome repetido: {golpe['nome']} ({nomes[nome]} e {hid}/{ctx})")
            nomes[nome] = f"{hid}/{ctx}"
            ass = golpe.get("assinatura", "").strip().lower()
            if ass in assinaturas:
                erros.append(f"assinatura repetida: {ass} ({assinaturas[ass]} e {hid}/{ctx})")
            assinaturas[ass] = f"{hid}/{ctx}"
    return erros


# ---------------------------------------------------------------- dano localizado
REGIOES = [  # (y_min, y_max, região) — y normalizado: 0 = pés, 1 = topo da cabeça
    (0.88, 1.01, "cabeça"), (0.78, 0.88, "pescoço/ombro"),
    (0.62, 0.78, "peito"), (0.48, 0.62, "abdômen"),
    (0.34, 0.48, "quadril/coxa"), (0.16, 0.34, "perna"), (0.0, 0.16, "pé/tornozelo"),
]


def regiao_do_corpo(x, y):
    """x: -1 (esquerda do alvo) a 1 (direita); y: 0 (pés) a 1 (cabeça)."""
    nome = next((r for lo, hi, r in REGIOES if lo <= y < hi), "fora do corpo")
    if abs(x) > 0.65 and 0.45 <= y < 0.88:
        nome = "braço " + ("esquerdo" if x < 0 else "direito")
    elif nome not in ("cabeça", "fora do corpo"):
        nome += (" (lado esquerdo)" if x < -0.25 else
                 " (lado direito)" if x > 0.25 else " central")
    return nome


def dano_localizado(forca, angulo_graus, x, y):
    """forca 0-100; angulo do golpe em graus (0 = horizontal, 90 = de cima para
    baixo, -90 = de baixo para cima); (x, y) ponto de impacto normalizado."""
    if not 0 <= forca <= 100:
        raise ValueError("forca deve estar entre 0 e 100")
    if not -1 <= x <= 1 or not 0 <= y <= 1:
        raise ValueError("ponto de impacto fora do corpo (x -1..1, y 0..1)")
    regiao = regiao_do_corpo(x, y)
    # Tipo de ferida pelo ângulo: rasante corta, frontal perfura, vertical esmaga.
    a = abs(angulo_graus)
    if a <= 30:
        tipo = "corte rasante"
    elif a <= 65:
        tipo = "corte profundo diagonal"
    else:
        tipo = "impacto/esmagamento vertical"
    # Severidade: força, com peso extra em regiões vitais.
    vital = 1.35 if regiao.startswith(("cabeça", "pescoço", "peito")) else 1.0
    indice = forca * vital
    if indice < 20:
        severidade, sangramento = "arranhão", 0.05
    elif indice < 45:
        severidade, sangramento = "ferida leve", 0.25
    elif indice < 75:
        severidade, sangramento = "ferida aberta", 0.6
    elif indice < 110:
        severidade, sangramento = "ferida grave", 1.0
    else:
        severidade, sangramento = "ferida crítica", 1.6
    rad = math.radians(angulo_graus)
    knock = forca / 100.0 * 6.0  # m/s, proposta de escala
    return {
        "regiao": regiao, "tipo_ferida": tipo, "severidade": severidade,
        "sangramento_relativo": round(sangramento, 2),
        "marca_visual": f"{severidade} em {regiao} ({tipo})",
        "hitstop_ms": round(min(160, 40 + forca * 1.2)),  # base do motor: 100 ms
        "knockback_ms": {"x": round(knock * math.cos(rad), 2),
                         "y": round(-knock * math.sin(rad), 2)},
        "reacao": ("recuo curto" if forca < 35 else
                   "cambaleio" if forca < 70 else "lançamento/queda"),
    }


# ---------------------------------------------------------------- combo
def janela_efetiva(hits, repeticoes_seguidas=0):
    """Janela de combo com decay: encolhe com o tamanho do combo e com a
    repetição do mesmo golpe (anti-spam), com piso jogável. Proposta."""
    janela = JANELA_COMBO_S - hits * 0.0035 - repeticoes_seguidas * 0.12
    return max(0.45, janela)


def simular_combo(total_hits=300, semente=7, intervalo_medio_s=0.30):
    """Simula um jogador variando golpes (regra anti-quebra: variar restaura
    a janela; repetir o mesmo golpe a encolhe). Retorna o resultado."""
    rng = random.Random(semente)
    golpes = ["neutro_1", "neutro_2", "neutro_3", "cima_lancador",
              "frente_investida", "pulando", "pos_dash", "slot_1"]
    hits, ultimo, repeticoes, quebrou_em = 0, None, 0, None
    for i in range(total_hits):
        golpe = rng.choice([g for g in golpes if g != ultimo])  # varia sempre
        repeticoes = repeticoes + 1 if golpe == ultimo else 0
        intervalo = max(0.12, rng.gauss(intervalo_medio_s, 0.07))
        if hits and intervalo > janela_efetiva(hits, repeticoes):
            quebrou_em = hits
            break
        hits += 1
        ultimo = golpe
    return {"hits_alcancados": hits, "meta": total_hits,
            "quebrou_em": quebrou_em,
            "janela_no_fim_s": round(janela_efetiva(hits), 3),
            "sustentou": hits >= total_hits}


# ---------------------------------------------------------------- movimento
def parametros_movimento(heroi_id):
    dados = carregar_json("movimento.json")
    base = dict(dados["base_motor_umbra25d"])
    var = dados["variacao_por_personagem_proposta"].get(heroi_id)
    if var is None:
        raise ValueError(f"herói desconhecido: {heroi_id}")
    return {"heroi": heroi_id, "base_motor": base, "variacao_proposta": var,
            "gravidade_subida_efetiva_ms2": round(
                base["gravidade_subida_ms2"] / var["tempo_ar_mult"], 2),
            "gravidade_descida_efetiva_ms2": round(
                base["gravidade_descida_ms2"] / var["tempo_ar_mult"], 2)}


# ---------------------------------------------------------------- CLI
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validar")
    d = sub.add_parser("dano")
    d.add_argument("--forca", type=float, required=True)
    d.add_argument("--angulo", type=float, default=0)
    d.add_argument("--x", type=float, default=0)
    d.add_argument("--y", type=float, required=True)
    c = sub.add_parser("combo")
    c.add_argument("--hits", type=int, default=300)
    m = sub.add_parser("movimento")
    m.add_argument("--heroi", required=True)
    args = p.parse_args(argv)

    if args.cmd == "validar":
        matriz = carregar_json("matriz_golpes.json")
        erros = validar_matriz(matriz)
        total = sum(len(h["golpes"]) for h in matriz["herois"].values())
        print(f"{len(matriz['herois'])} heróis, {len(matriz['contextos'])} contextos, "
              f"{total} golpes")
        if erros:
            print("ERROS:")
            [print(" -", e) for e in erros]
            return 1
        print("Matriz completa e singular: nenhum contexto vazio, nenhum golpe repetido.")
        return 0
    if args.cmd == "dano":
        print(json.dumps(dano_localizado(args.forca, args.angulo, args.x, args.y),
                         ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "combo":
        print(json.dumps(simular_combo(args.hits), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "movimento":
        print(json.dumps(parametros_movimento(args.heroi), ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
