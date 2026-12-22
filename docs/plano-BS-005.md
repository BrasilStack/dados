# Plano BS-005 — catálogo versionado de referência

Status: implementação revisada localmente; PR em preparação

## Escopo
Manifesto versionado e validador offline de schema e integridade, demonstrados por fixture inteiramente sintética. Nenhum acervo externo foi importado.

## Decisões
Licença da base e licença declarada por registro são campos distintos. Vigência declarada pela fonte não equivale a verificação BrasilStack. Caminho de artefato deve permanecer junto ao manifesto. O validador confere schema Draft 2020-12, SHA-256 e tamanho, sem consultar rede.

## Evidências
- `docs/schemas/manifesto-catalogo.v1.schema.json`
- `fixtures/catalogo-sintetico/manifesto.json` e `itens.json`
- `scripts/validar_catalogo.py`
- `tests/test_catalogo.py`
- `docs/fontes-candidatas.md`

## Fontes candidatas e limites
`ctresb/leis`: licença MIT para código/scripts não foi extrapolada aos dados; README reporta conversão e OCR. `wrpbr/legislacao-federal-brasileira`: ODbL 1.0 declarada, atribuição e share-alike para base derivada conforme README; vigência não verificada. Nenhum item foi copiado; análise jurídica/licença e proveniência por registro permanecem necessárias.

## Verificação
- `python3 -m unittest discover -s tests -v`: 5 testes passaram.
- `python3 scripts/validar_catalogo.py fixtures/catalogo-sintetico/manifesto.json`: válido.
- `python3 -m compileall -q scripts tests`: passou.
- `git diff --check`: passou.
- Revisão independente: sem bloqueios críticos; adicionada cobertura para tamanho divergente.

## Registro
- 2026-12-22: BS-005 iniciada após BS-004 aceita; issue #1 aberta. Implementada fixture sintética e validador, testes e revisão independente passaram; PR ainda não publicado.
