# Horas Complementares

**Catálogo aberto de formação em tecnologia.**

Um índice colaborativo de cursos, especializações, bootcamps, palestras e
eventos de tecnologia — com instituição, custo, duração, natureza do
certificado e link oficial. Pensado para quem precisa de **horas
complementares** na graduação e, ao mesmo tempo, para quem está montando
currículo, mudando de área ou buscando uma especialização.

> Participação em palestra ou evento **não equivale** a certificação
> profissional. O campo `natureza` de cada registro deixa isso explícito.

## Como usar

- Navegue pelo [`CATALOG.md`](CATALOG.md) ou consulte [`catalog.json`](catalog.json).
- Cada curso é um arquivo YAML em `courses/<area>/<slug>.yml` — a fonte da
  verdade do catálogo.
- Filtre por `area`, `natureza`, `custo`, `idioma`, `instituicao` e
  `status`.

### Natureza da formação

| Código | Significado |
|---|---|
| `A` | certificação profissional de mercado |
| `B` | especialização ou formação longa |
| `C` | curso técnico ou MOOC com programa e avaliação |
| `D` | workshop, bootcamp ou imersão |
| `E` | palestra, webinar ou evento pontual |

### Custo

| Valor | Significado |
|---|---|
| `gratuito` | curso e certificado sem custo |
| `pago` | há custo para cursar e/ou certificado |
| `conteudo-gratuito-certificado-pago` | conteúdo auditável grátis; certificado exige pagamento |

### Status

- `a-verificar` — registro extraído de documento local; falta confirmar a
  URL oficial.
- `verificado` — link oficial confirmado.

## Áreas

`programacao` · `web` · `dados-ia` · `seguranca-redes` · `cloud` ·
`engenharia-software` · `produto-gestao` · `marketing-design` · `outros`

## Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Resumo: um arquivo YAML por curso
em `courses/<area>/`, sem PDFs, prints ou dados pessoais. Índices
(`CATALOG.md`, `catalog.json`) são gerados — nunca editados à mão.

## Licença

O catálogo (curadoria, textos e metadados) é licenciado sob
[CC BY 4.0](LICENSE). Modelos de certificado das instituições **não** fazem
parte do repositório.

## Privacidade

Nenhum certificado, print ou imagem entra neste repositório. Registros não
contêm nome completo, códigos de verificação, QR codes ou datas de
nascimento — apenas metadados públicos do curso e links oficiais.
