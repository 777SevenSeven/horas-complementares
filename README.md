# Horas Complementares

**Catálogo aberto de formação em tecnologia.**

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

## Navegação rápida

- [`CATALOG.md`](CATALOG.md) — todos os cursos e eventos
- [`catalog.json`](catalog.json) — dados completos para filtragem
- [`courses/`](courses/) — formações por instituição e custo
- [`events/`](events/) — palestras, hackathons e eventos
- [`companies/`](companies/) — formações por instituição
- [`collections/`](collections/) — recortes por área, custo, duração,
  idioma, eventos e trilhas
- [`badges/`](badges/) — badges digitais (Credly)

## Áreas de conhecimento

`dados-ia` (27) · `web` (20) · `seguranca-redes` (17) ·
`marketing-design` (14) · `outros` (10) · `programacao` (8) ·
`produto-gestao` (6) · `cloud` (4) · `engenharia-software` (2)

Detalhes em [`collections/areas/`](collections/areas/).

## Instituições

Programming Hub · Programming Hero · HackerX · SoloLearn · Cisco
Networking Academy/OpenEDG · Google · Microsoft · Meta · GitLab ·
Starweaver · Domestika · Data Science Academy · Fundação Bradesco ·
Fundação Estudar · Escola do Trabalhador 4.0 · UTFPR · Alura ·
Dev em Dobro · Digital Innovation One · Econodata · Prefeitura de Assaí ·
Goethe-Institut/DWIH · freeCodeCamp · Codeliber · MIMO

Lista completa em [`companies/`](companies/).

## Gratuitos e pagos

- [`collections/custos/gratuito.md`](collections/custos/gratuito.md) — 87
- [`collections/custos/conteudo-gratuito-certificado-pago.md`](collections/custos/conteudo-gratuito-certificado-pago.md) — 17
- [`collections/custos/pago.md`](collections/custos/pago.md) — 4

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
