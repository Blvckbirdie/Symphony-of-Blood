#!/usr/bin/env python3
"""Testes do Animação Lab. Rodar: python3 -m unittest discover -s testes -v
(a partir da pasta animacao-lab/)"""
import copy
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import animacao_lab as lab


class TestMatriz(unittest.TestCase):
    def setUp(self):
        self.matriz = lab.carregar_json("matriz_golpes.json")

    def test_matriz_real_valida(self):
        self.assertEqual(lab.validar_matriz(self.matriz), [])

    def test_cinco_herois_todos_contextos(self):
        self.assertEqual(set(self.matriz["herois"]),
                         {"alaric", "roderick", "morgana", "calenor", "borin"})
        for heroi in self.matriz["herois"].values():
            self.assertEqual(set(heroi["golpes"]), set(self.matriz["contextos"]))

    def test_detecta_contexto_vazio(self):
        m = copy.deepcopy(self.matriz)
        del m["herois"]["borin"]["golpes"]["pos_dash"]
        self.assertTrue(any("pos_dash" in e for e in lab.validar_matriz(m)))

    def test_detecta_golpe_repetido_entre_herois(self):
        m = copy.deepcopy(self.matriz)
        m["herois"]["borin"]["golpes"]["neutro_1"]["nome"] = \
            m["herois"]["alaric"]["golpes"]["neutro_1"]["nome"]
        self.assertTrue(any("nome repetido" in e for e in lab.validar_matriz(m)))

    def test_detecta_assinatura_repetida(self):
        m = copy.deepcopy(self.matriz)
        m["herois"]["calenor"]["golpes"]["pulando"]["assinatura"] = \
            m["herois"]["morgana"]["golpes"]["pulando"]["assinatura"]
        self.assertTrue(any("assinatura repetida" in e for e in lab.validar_matriz(m)))


class TestDanoLocalizado(unittest.TestCase):
    def test_regioes(self):
        self.assertEqual(lab.regiao_do_corpo(0, 0.95), "cabeça")
        self.assertEqual(lab.regiao_do_corpo(0.1, 0.70), "peito central")
        self.assertEqual(lab.regiao_do_corpo(-0.8, 0.65), "braço esquerdo")
        self.assertEqual(lab.regiao_do_corpo(0.3, 0.25), "perna (lado direito)")

    def test_forca_e_angulo_mudam_ferida(self):
        leve = lab.dano_localizado(15, 10, 0, 0.7)
        grave = lab.dano_localizado(90, 80, 0, 0.95)
        self.assertEqual(leve["tipo_ferida"], "corte rasante")
        self.assertEqual(grave["tipo_ferida"], "impacto/esmagamento vertical")
        self.assertGreater(grave["sangramento_relativo"], leve["sangramento_relativo"])
        self.assertGreater(grave["hitstop_ms"], leve["hitstop_ms"])

    def test_knockback_segue_angulo(self):
        horizontal = lab.dano_localizado(50, 0, 0, 0.7)
        de_cima = lab.dano_localizado(50, 90, 0, 0.7)
        self.assertGreater(horizontal["knockback_ms"]["x"], 2.9)
        self.assertLess(de_cima["knockback_ms"]["y"], -2.9)

    def test_entrada_invalida(self):
        with self.assertRaises(ValueError):
            lab.dano_localizado(150, 0, 0, 0.5)
        with self.assertRaises(ValueError):
            lab.dano_localizado(50, 0, 0, 1.5)


class TestCombo(unittest.TestCase):
    def test_janela_comeca_travada_e_decai(self):
        self.assertEqual(lab.janela_efetiva(0), 1.6)
        self.assertLess(lab.janela_efetiva(200), lab.janela_efetiva(50))
        self.assertGreaterEqual(lab.janela_efetiva(10000), 0.45)

    def test_repetir_encolhe_janela(self):
        self.assertLess(lab.janela_efetiva(50, 3), lab.janela_efetiva(50, 0))

    def test_combo_300_hits_variando(self):
        r = lab.simular_combo(300)
        self.assertTrue(r["sustentou"], r)
        self.assertEqual(r["hits_alcancados"], 300)

    def test_combo_quebra_com_intervalo_longo(self):
        r = lab.simular_combo(300, intervalo_medio_s=2.0)
        self.assertFalse(r["sustentou"])


class TestMovimento(unittest.TestCase):
    def test_base_castlevania_do_motor(self):
        p = lab.parametros_movimento("alaric")
        self.assertEqual(p["base_motor"]["gravidade_subida_ms2"], -36)
        self.assertEqual(p["base_motor"]["gravidade_descida_ms2"], -52)
        self.assertEqual(p["base_motor"]["simulacao_hz"], 120)

    def test_borin_cai_mais_rapido_que_morgana(self):
        borin = lab.parametros_movimento("borin")
        morgana = lab.parametros_movimento("morgana")
        self.assertLess(borin["gravidade_descida_efetiva_ms2"],
                        morgana["gravidade_descida_efetiva_ms2"])

    def test_heroi_desconhecido(self):
        with self.assertRaises(ValueError):
            lab.parametros_movimento("libras")


if __name__ == "__main__":
    unittest.main()
