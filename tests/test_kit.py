import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kit import conferir, custo, sessao  # noqa: E402
from kit.__main__ import main  # noqa: E402
from kit.receitas import LINGUAS, RECEITAS, texto  # noqa: E402


def rodar(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        main(list(args))
    return buf.getvalue()


class Custo(unittest.TestCase):
    def test_hora_de_video_e_4_20(self):
        r = custo.calcular(custo.Sessao(min_video=60))
        self.assertAlmostEqual(r["total"], 4.20)

    def test_hora_de_audio_e_3(self):
        self.assertAlmostEqual(custo.calcular(custo.Sessao(min_audio=60))["total"], 3.00)

    def test_standby_barateia(self):
        # 4 min de vídeo + 6 de standby = 0,28 + 0,12 = 0,40 (contra 0,70 tudo ativo)
        r = custo.calcular(custo.Sessao(min_video=4, min_standby=6))
        self.assertAlmostEqual(r["total"], 0.40)

    def test_backend_e_somado_a_parte(self):
        r = custo.calcular(custo.Sessao(min_video=5, backend="gpt-6-luna",
                                        tokens_entrada=1_000_000, tokens_saida=1_000_000))
        self.assertAlmostEqual(r["live_por_sessao"], 0.35)
        self.assertAlmostEqual(r["backend_por_sessao"], 0.60)  # tabela Standard: 0,10 + 0,50
        self.assertAlmostEqual(r["total"], 0.95)

    def test_suporte_mil_chamadas(self):
        _, s = custo.CENARIOS["suporte"]
        r = custo.calcular(s)
        self.assertAlmostEqual(r["live_por_sessao"] * 1000, 350.0)
        self.assertAlmostEqual(r["total"], 353.0)

    def test_erros(self):
        with self.assertRaises(ValueError):
            custo.calcular(custo.Sessao(min_video=-1))
        with self.assertRaises(ValueError):
            custo.calcular(custo.Sessao(min_video=1, backend="gpt-99"))

    def test_usd_com_virgula(self):
        self.assertEqual(custo.usd(4.2), "US$ 4,20")
        self.assertEqual(custo.usd(1234.5), "US$ 1.234,50")
        self.assertEqual(custo.usd(0.0035), "US$ 0,0035")

    def test_cli_cenarios(self):
        out = rodar("custo", "--cenario", "todos")
        self.assertIn("US$ 4,20", out)
        self.assertIn("backend é à parte", out)


class Precos(unittest.TestCase):
    def test_backend_e_a_tabela_standard_nao_a_batch(self):
        from kit.precos import BACKEND
        self.assertEqual(BACKEND["gpt-6-luna"], {"entrada": 0.10, "saida": 0.50})
        self.assertEqual(BACKEND["gpt-6.3-astra"], {"entrada": 8.00, "saida": 40.00})


class Receitas(unittest.TestCase):
    def test_todas_tem_tres_linguas(self):
        for nome, r in RECEITAS.items():
            for campo in ("nome", "camera", "cuidado", "instrucoes"):
                for L in LINGUAS:
                    self.assertTrue(r[campo][L].strip(), f"{nome}.{campo}.{L}")

    def test_todas_as_receitas_tiram_5_nas_3_linguas(self):
        for nome in RECEITAS:
            for L in LINGUAS:
                r = conferir.conferir(texto(nome, L))
                faltam = [p["ponto"] for p in r["pontos"] if not p["ok"]]
                self.assertEqual(r["nota"], 5, f"{nome}/{L} falta {faltam}")
                self.assertLessEqual(r["palavras"], conferir.LIMITE_PALAVRAS, f"{nome}/{L} longo")


class Conferir(unittest.TestCase):
    """As 3 entradas: certa, errada e certa escrita de outro jeito, em cada língua."""

    def test_errada_pt_en_es(self):
        for t in ("Me ajude a treinar.", "Help me work out.", "Ayúdame a entrenar."):
            self.assertLessEqual(conferir.conferir(t)["nota"], 1, t)

    def test_certa_de_outro_jeito_pt(self):
        t = ("Seja meu tutor de inglês. Me corrija imediatamente quando eu errar a pronúncia. "
             "Aguarde eu concluir a frase. Se a imagem estiver ruim, peça um ângulo melhor. "
             "Jamais afirme que falei certo sem ter ouvido.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_certa_de_outro_jeito_en(self):
        t = ("Act as my chess coach. Interrupt right away if I touch a piece that hangs. "
             "Stay quiet while I think. If the board is out of frame, ask me to move closer. "
             "Don't claim a move is good unless you saw the board.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_certa_de_outro_jeito_es(self):
        t = ("Haz el papel de mi profesor de yoga. Interrúmpeme de inmediato si pierdo la postura. "
             "Espera a que termine la respiración. Si no se ve mi cuerpo, pide que me acerque. "
             "Nunca afirmes que la postura está bien sin verla.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_falta_um_aponta_qual(self):
        t = "Você é meu trainer. Me interrompa na hora. Espere eu terminar. Nunca diga que contou sem ver."
        r = conferir.conferir(t)
        self.assertEqual(r["nota"], 4)
        self.assertEqual([p["ponto"] for p in r["pontos"] if not p["ok"]], ["ver"])

    def test_longo_avisa(self):
        r = conferir.conferir("Você é meu ajudante. " + "palavra " * 200)
        self.assertTrue(any("longo" in a for a in r["avisos"]))

    def test_cli_conferir_arquivo(self):
        p = Path(__file__).with_name("_prompt_tmp.txt")
        p.write_text(texto("treino"), encoding="utf-8")
        try:
            self.assertIn("nota 5/5", rodar("conferir", str(p)))
        finally:
            p.unlink()


class Sessao(unittest.TestCase):
    def test_monta_com_backend_quando_a_receita_delega(self):
        s = sessao.montar("conserto")
        self.assertEqual(s["model"], "gpt-live-1.2")
        self.assertEqual(s["delegation"]["type"], "responses")
        self.assertEqual(s["delegation"]["responses"]["model"], "gpt-6-luna")
        self.assertEqual(sessao.validar(s), [])

    def test_sem_backend_quando_a_receita_nao_delega(self):
        s = sessao.montar("treino")
        self.assertNotIn("delegation", s)
        self.assertEqual(s["speech_eagerness"], "high")

    def test_voz_e_client(self):
        s = sessao.montar("suporte", "es", voz="lino", backend="client")
        self.assertEqual(s["audio"]["output"]["voice"], "lino")
        self.assertEqual(s["delegation"], {"type": "client"})

    def test_invalidos(self):
        with self.assertRaises(ValueError):
            sessao.montar("treino", eagerness="max")
        with self.assertRaises(KeyError):
            sessao.montar("nada")
        self.assertTrue(sessao.validar({"model": "gpt-live-1", "instructions": ""}))

    def test_cli_sessao_json(self):
        s = json.loads(rodar("sessao", "leitura", "--lingua", "en"))
        self.assertTrue(s["instructions"].startswith("You are my reader"))


class Exemplo(unittest.TestCase):
    def test_app_web_usa_o_kit(self):
        raiz = Path(__file__).resolve().parents[1] / "exemplos" / "app-web"
        srv = (raiz / "server.mjs").read_text(encoding="utf-8")
        html = (raiz / "index.html").read_text(encoding="utf-8")
        self.assertIn("/v1/live/sessions", srv + html)
        self.assertIn("sessao.json", srv)
        self.assertNotIn("session.start\"", html)  # o POST já inicia a sessão
        self.assertIn('addTransceiver("video"', html)
        self.assertIn("session.started", html)


if __name__ == "__main__":
    unittest.main()
