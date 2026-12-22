# Fontes candidatas para catálogo de legislação

Consulta: 2026-12-22. Este registro orienta avaliação de ingestão; não é parecer jurídico nem valida conteúdo ou vigência.

| Candidato | Escopo e proveniência declarados | Licença declarada | Limites e decisão atual |
|---|---|---|---|
| [ctresb/leis](https://github.com/ctresb/leis) | Repositório de textos em Markdown, com metadados e links de origem; README informa conversões e OCR. | `LICENSE` aplica MIT aos scripts/código e separa os textos oficiais reproduzidos. | Não inferir licença de todos os dados a partir da licença do código. Conversão/OCR e cobertura precisam ser avaliadas por registro. Candidato, sem importação. |
| [wrpbr/legislacao-federal-brasileira](https://huggingface.co/datasets/wrpbr/legislacao-federal-brasileira/blob/main/README.md) | README declara snapshot de 2026-11-20, 29.433 registros federais, origem Normas.leg.br/Senado e carga inicial de `ctresb/leis`. Informa que a vigência não é verificada. | README declara ODbL 1.0 para a base, atribuição ao OKF Index e share-alike para base derivada publicada. Há também campo `licenca_da_fonte` por registro. | Licença da base e licença da fonte são dimensões distintas. A obrigação de base derivada deve ser avaliada antes de redistribuir. Candidato, sem importação. |

## Metadados a preservar em uma futura ingestão

- identificador de fonte/dataset, URL, snapshot/commit e instante de captura;
- identificador do registro e URN quando existentes, além da URL do texto;
- licença da base, atribuição exigida, licença declarada pela fonte e evidência correspondente;
- versão do schema/adaptador, hash SHA-256 e tamanho do artefato ingerido;
- status de vigência tal como reportado pela fonte, marcado como não verificado pelo BrasilStack;
- relatório de registros omitidos, incompletos ou rejeitados;
- transformação aplicada, inclusive conversão ou OCR, quando conhecida.

O manifesto da fixture sintética usa campos independentes para licença da base e licença declarada no registro. Ainda não existe adaptador para os candidatos nem decisão de redistribuição.
