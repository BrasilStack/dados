#!/usr/bin/env python3
"""Valida manifesto de catálogo e integridade do artefato local, sem rede."""

import argparse
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "docs/schemas/manifesto-catalogo.v1.schema.json"


class ErroCatalogo(ValueError):
    """Manifesto ou artefato inválido."""


def validar(manifesto_path: Path) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    erros = sorted(validator.iter_errors(manifesto), key=lambda erro: list(erro.path))
    if erros:
        detalhes = "; ".join(f"{'.'.join(map(str, erro.path))}: {erro.message}" for erro in erros)
        raise ErroCatalogo(f"manifesto não corresponde ao schema: {detalhes}")

    raiz = manifesto_path.parent.resolve()
    artefato = (raiz / manifesto["artifact"]["path"]).resolve()
    if artefato == raiz or raiz not in artefato.parents:
        raise ErroCatalogo("caminho do artefato deve permanecer no diretório do manifesto")
    if not artefato.is_file():
        raise ErroCatalogo("artefato não encontrado")

    conteudo = artefato.read_bytes()
    observado = hashlib.sha256(conteudo).hexdigest()
    if observado != manifesto["artifact"]["sha256"]:
        raise ErroCatalogo("SHA-256 do artefato não confere com o manifesto")
    if len(conteudo) != manifesto["artifact"]["sizeBytes"]:
        raise ErroCatalogo("tamanho do artefato não confere com o manifesto")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifesto", type=Path, help="caminho para manifesto.json")
    args = parser.parse_args()
    try:
        validar(args.manifesto)
    except (ErroCatalogo, OSError, json.JSONDecodeError) as erro:
        parser.exit(1, f"inválido: {erro}\n")
    print(f"válido: {args.manifesto}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
