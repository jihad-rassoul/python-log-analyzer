import unittest
from analyzer import parse_linha, analisar, relatorio_md

LINHAS = [
    "2026-12-23T10:00:00 IP=192.168.0.10 METHOD=GET PATH=/api/pedidos STATUS=200 MS=120",
    "2026-12-23T10:01:00 IP=10.0.0.15 METHOD=POST PATH=/api/pedidos STATUS=500 MS=900",
    "2026-12-23T10:02:00 IP=10.0.0.15 METHOD=POST PATH=/api/pedidos STATUS=500 MS=800",
    "linha quebrada sem formato",
]

class TestAnalyzer(unittest.TestCase):
    def setUp(self):
        self.registros = [r for r in (parse_linha(l) for l in LINHAS) if r]

    def test_parse_ignora_linha_invalida(self):
        self.assertEqual(len(self.registros), 3)
        self.assertIsNone(parse_linha("nada a ver"))

    def test_agregados(self):
        resumo = analisar(self.registros)
        self.assertEqual(resumo["total"], 3)
        self.assertEqual(resumo["erros"], 2)
        self.assertEqual(resumo["erros_por_ip"]["10.0.0.15"], 2)
        self.assertEqual(resumo["mais_lentos"][0]["ms"], 900)

    def test_relatorio_contem_endpoint(self):
        self.assertIn("/api/pedidos", relatorio_md(analisar(self.registros)))

if __name__ == "__main__":
    unittest.main()
