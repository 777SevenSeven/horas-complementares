# Horas Complementares

**Catálogo aberto de formação em tecnologia.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-blue.svg)](LICENSE)
[![Cursos](https://img.shields.io/badge/cursos-108-informational)](CATALOG.md)
[![Eventos](https://img.shields.io/badge/eventos-5-informational)](events/)
[![Instituições](https://img.shields.io/badge/instituições-25-informational)](companies/)
[![Badges](https://img.shields.io/badge/badges_Credly-20-informational)](badges/)
[![Idioma](https://img.shields.io/badge/idioma-Português-green)](#)

Um índice colaborativo de cursos, especializações, bootcamps, palestras e
eventos de tecnologia — com instituição, custo, duração, natureza do
certificado e link oficial. Pensado para quem precisa de **horas
complementares** na graduação e, ao mesmo tempo, para quem está montando
currículo, mudando de área ou buscando uma especialização.

> Participação em palestra ou evento **não equivale** a certificação
> profissional. O campo `natureza` de cada registro deixa isso explícito.

## Números

| Métrica | Valor |
|---|---|
| Cursos catalogados | 108 |
| Eventos (palestras, hackathons, game jams) | 5 |
| Instituições | 25 |
| Badges digitais (Credly) | 20 |
| Gratuitos | 87 |
| Conteúdo grátis, certificado pago | 17 |
| Pagos | 4 |

## Qualidade dos dados

| Indicador | Valor |
|---|---|
| Registros verificados (link oficial confirmado) | 2 |
| Aguardando verificação | 111 |
| Com duração informada | 32 |

## Explore o catálogo

| Área | Cursos | Índice |
|---|---:|---|
| Dados e IA | 27 | [explorar](collections/areas/dados-ia.md) |
| Web | 20 | [explorar](collections/areas/web.md) |
| Segurança e redes | 17 | [explorar](collections/areas/seguranca-redes.md) |
| Marketing e design | 14 | [explorar](collections/areas/marketing-design.md) |
| Outros | 10 | [explorar](collections/areas/outros.md) |
| Programação | 8 | [explorar](collections/areas/programacao.md) |
| Produto e gestão | 6 | [explorar](collections/areas/produto-gestao.md) |
| Cloud | 4 | [explorar](collections/areas/cloud.md) |
| Engenharia de software | 2 | [explorar](collections/areas/engenharia-software.md) |

Outros recortes: [por custo](collections/custos/) ·
[por duração](collections/duracao/) · [por idioma](collections/idiomas/) ·
[eventos](collections/eventos/) · [trilhas](collections/trilhas/)

## Destaques

- **Google AI Professional Certificate** (natureza `A`) —
  [registro](courses/google/conteudo-gratuito-certificado-pago/google-ai-professional-certificate/README.md)
- **Especialização em Design Gráfico** (Domestika, natureza `B`) —
  [registro](courses/domestika/pago/especializacao-design-grafico/README.md)
- **Bootcamp Riachuelo — Cibersegurança** (DIO, 40 h) —
  [registro](courses/digital-innovation-one/gratuito/bootcamp-riachuelo-ciberseguranca/README.md)
- **HackaSun 2024** — 1º lugar, Categoria 02 —
  [evento](events/hackasun-2024/README.md)

## Navegação rápida

- [`CATALOG.md`](CATALOG.md) — todos os cursos e eventos
- [`catalog.json`](catalog.json) — dados completos para filtragem
- [`courses/`](courses/) — formações por instituição e custo
- [`events/`](events/) — palestras, hackathons e eventos
- [`companies/`](companies/) — formações por instituição
- [`badges/`](badges/) — badges digitais (Credly)

## Estrutura

```
courses/<instituicao>/<custo>/<curso>/
    README.md        apresentação amigável do curso
    metadata.yml     dados estruturados (fonte da verdade)
    links.md         links oficiais

events/<evento>/                  palestras, hackathons, game jams
    README.md · metadata.yml · links.md

companies/<instituicao>/README.md   diretório de instituições
badges/credly/<badge>.yml           badges digitais (Credly)
collections/                        índices navegáveis gerados
    areas/    custos/    duracao/    idiomas/    eventos/    trilhas/
scripts/                            automação e geração de índices
schemas/                            modelos e validação dos metadados
CATALOG.md        índice geral (gerado)
catalog.json      catálogo completo em JSON (gerado)
CONTRIBUTING.md   como contribuir
```

### Custo (subpasta de `courses/`)

| Pasta | Significado |
|---|---|
| `gratuito` | curso e certificado sem custo |
| `pago` | há custo para cursar e/ou certificado |
| `conteudo-gratuito-certificado-pago` | conteúdo auditável grátis; certificado exige pagamento |

### Natureza da formação

| Código | Significado |
|---|---|
| `A` | certificação profissional de mercado |
| `B` | especialização ou formação longa |
| `C` | curso técnico ou MOOC com programa e avaliação |
| `D` | workshop, bootcamp ou imersão |
| `E` | palestra, webinar ou evento pontual |

### Status

- `a-verificar` — registro extraído de documento local; falta confirmar a
  URL oficial.
- `verificado` — link oficial confirmado.

## Desenvolvimento

Requisitos: Python 3.10+ e PyYAML.

```bash
pip install pyyaml

# regenera CATALOG.md, catalog.json, companies/ e collections/
python scripts/build_catalog.py

# importa badges do perfil público do Credly (opcional)
python scripts/import_credly.py
```

## Como contribuir

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Resumo: uma pasta por formação em
`courses/` ou `events/`, sem PDFs, prints ou dados pessoais. Índices são
gerados — nunca editados à mão.

## Critérios de catalogação

- Um registro por formação; duplicatas em formatos diferentes viram um
  único item.
- Nada é promovido de `natureza` sem evidência no documento ou na página
  oficial.
- Sem duração, preço ou link inventados — na dúvida, `desconhecido` ou
  `a-verificar`.
- Eventos ficam em `events/`; badges digitais em `badges/` — nunca
  misturados com cursos.

## Privacidade

Nenhum certificado, print ou imagem entra neste repositório. Registros não
contêm nome completo, códigos de verificação, QR codes ou datas de
nascimento — apenas metadados públicos do curso e links oficiais.

## Licença

O catálogo (curadoria, textos e metadados) é licenciado sob
[CC BY 4.0](LICENSE). Certificados e modelos das instituições **não**
fazem parte do repositório.
