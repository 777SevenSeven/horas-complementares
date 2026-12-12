# Horas Complementares

**Catálogo aberto de formação em tecnologia.**

Um índice colaborativo de cursos, especializações, bootcamps, palestras e
eventos de tecnologia — com instituição, custo, duração, natureza do
certificado e link oficial. Pensado para quem precisa de **horas
complementares** na graduação e, ao mesmo tempo, para quem está montando
currículo, mudando de área ou buscando uma especialização.

> Participação em palestra ou evento **não equivale** a certificação
> profissional. O campo `natureza` de cada registro deixa isso explícito.

## Estrutura

```
courses/<instituicao>/<custo>/<curso>/
    README.md        apresentação amigável do curso
    metadata.yml     dados estruturados (fonte da verdade)
    links.md         links oficiais

companies/<instituicao>/README.md   diretório de instituições
badges/credly/<badge>.yml           badges digitais (Credly)
collections/                        índices navegáveis gerados
    areas/    custos/    duracao/    idiomas/    trilhas/
CATALOG.md        índice geral por área (gerado)
catalog.json      catálogo completo em JSON (gerado)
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

## Navegar

- [`CATALOG.md`](CATALOG.md) — todos os cursos por área.
- [`companies/`](companies/) — formações agrupadas por instituição.
- [`collections/`](collections/) — recortes por área, custo, duração,
  idioma e trilhas de estudo.
- [`catalog.json`](catalog.json) — dados completos para filtragem.

## Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Resumo: uma pasta por curso em
`courses/<instituicao>/<custo>/<curso>/`, sem PDFs, prints ou dados
pessoais. Índices são gerados — nunca editados à mão.

## Licença

O catálogo (curadoria, textos e metadados) é licenciado sob
[CC BY 4.0](LICENSE). Certificados e modelos das instituições **não**
fazem parte do repositório.

## Privacidade

Nenhum certificado, print ou imagem entra neste repositório. Registros não
contêm nome completo, códigos de verificação, QR codes ou datas de
nascimento — apenas metadados públicos do curso e links oficiais.
