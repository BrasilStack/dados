<!-- brasilstack-brand:start -->
<p align="center">
  <img src="assets/branding/header.svg" alt="Dados | BrasilStack" width="100%">
</p>
<p align="center">
  <img src="assets/branding/badge-projeto.svg" alt="Projeto: BrasilStack">
  <img src="assets/branding/badge-idioma.svg" alt="Idioma: PT-BR">
  <img src="assets/branding/badge-area.svg" alt="Domínio: Plataforma">
  <img src="assets/branding/badge-tipo.svg" alt="Tipo: Produto">
  <img src="assets/branding/badge-open-source.svg" alt="Open source: Apache-2.0">
</p>
<!-- brasilstack-brand:end -->

# dados

Dados de referência e classificações versionados.

Projeto em planejamento; não utilizar como fonte oficial ou em produção.

## Catálogo versionado

O formato de manifesto registra versão, jurisdição, origem, snapshot, licenças, estado de verificação, caminho, tamanho e SHA-256 do artefato. O validador opera offline:

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validar_catalogo.py fixtures/catalogo-sintetico/manifesto.json
python3 -m unittest discover -s tests -v
```

A fixture incluída é integralmente sintética. O validador comprova schema, hash, tamanho e confinamento do caminho; não valida conteúdo, vigência, licença ou autenticidade da fonte.

## Fontes candidatas

`ctresb/leis` e `wrpbr/legislacao-federal-brasileira` estão documentadas em `docs/fontes-candidatas.md`, mas nenhum dado desses acervos foi importado. A ingestão depende de revisão de proveniência, condições de licença e cobertura por registro.

## Licença

Código aberto sob a [Apache License 2.0](LICENSE). A licença não concede direito de uso das marcas BrasilStack; materiais de terceiros seguem as próprias licenças.
