import json
import tempfile
import unittest
from pathlib import Path

from scripts.validar_catalogo import ErroCatalogo, validar

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/catalogo-sintetico"


class CatalogoTests(unittest.TestCase):
    def test_fixture_sintetica_e_integridade_validam(self):
        validar(FIXTURE / "manifesto.json")

    def test_hash_incorreto_e_rejeitado(self):
        manifesto = json.loads((FIXTURE / "manifesto.json").read_text(encoding="utf-8"))
        manifesto["artifact"]["sha256"] = "0" * 64
        with tempfile.TemporaryDirectory() as diretorio:
            raiz = Path(diretorio)
            (raiz / "itens.json").write_bytes((FIXTURE / "itens.json").read_bytes())
            (raiz / "manifesto.json").write_text(json.dumps(manifesto), encoding="utf-8")
            with self.assertRaisesRegex(ErroCatalogo, "SHA-256"):
                validar(raiz / "manifesto.json")

    def test_tamanho_incorreto_e_rejeitado(self):
        manifesto = json.loads((FIXTURE / "manifesto.json").read_text(encoding="utf-8"))
        manifesto["artifact"]["sizeBytes"] += 1
        with tempfile.TemporaryDirectory() as diretorio:
            raiz = Path(diretorio)
            (raiz / "itens.json").write_bytes((FIXTURE / "itens.json").read_bytes())
            (raiz / "manifesto.json").write_text(json.dumps(manifesto), encoding="utf-8")
            with self.assertRaisesRegex(ErroCatalogo, "tamanho"):
                validar(raiz / "manifesto.json")

    def test_schema_rejeita_status_de_licenca_desconhecido_em_vocabulario(self):
        manifesto = json.loads((FIXTURE / "manifesto.json").read_text(encoding="utf-8"))
        manifesto["source"]["licenseStatus"] = "aprovada-sem-evidencia"
        with tempfile.TemporaryDirectory() as diretorio:
            raiz = Path(diretorio)
            (raiz / "itens.json").write_bytes((FIXTURE / "itens.json").read_bytes())
            (raiz / "manifesto.json").write_text(json.dumps(manifesto), encoding="utf-8")
            with self.assertRaisesRegex(ErroCatalogo, "schema"):
                validar(raiz / "manifesto.json")

    def test_caminho_fora_do_catalogo_e_rejeitado(self):
        manifesto = json.loads((FIXTURE / "manifesto.json").read_text(encoding="utf-8"))
        manifesto["artifact"]["path"] = "../README.md"
        with tempfile.TemporaryDirectory() as diretorio:
            raiz = Path(diretorio)
            (raiz / "manifesto.json").write_text(json.dumps(manifesto), encoding="utf-8")
            with self.assertRaisesRegex(ErroCatalogo, "permanecer"):
                validar(raiz / "manifesto.json")


if __name__ == "__main__":
    unittest.main()
