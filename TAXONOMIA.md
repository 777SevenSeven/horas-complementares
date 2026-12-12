# Taxonomy

Official reference for classifying programs and events in the catalog.
When two criteria seem to apply, use this document to decide. When in
real doubt, prefer `desconhecido`/`outro` and note the doubt in the pull
request — never invent a classification. A Portuguese version is
available at [TAXONOMIA.pt-BR.md](TAXONOMIA.pt-BR.md).

## The three independent axes

Each record answers three different questions. Do not confuse them:

| Axis | Question | Where it lives |
|---|---|---|
| `natureza` | What does the certificate prove? | metadata + index |
| `tipo_formacao` / `categoria` | What is the format of the experience? | physical folder |
| `preparacao_para` | Which credential does it prepare for? | metadata + index |

A course can be `natureza: C` (MOOC with assessment), `tipo_formacao:
mooc` and `preparacao_para: certificacao-profissional` at the same time
— they are distinct dimensions.

## `natureza` — what the document proves

| Code | Meaning |
|---|---|
| `A` | professional market certification (credential with market value) |
| `B` | specialization or long program |
| `C` | technical course or MOOC with curriculum and assessment |
| `D` | workshop, bootcamp or immersion |
| `E` | lecture, webinar or one-off event |

Rule: only promote the nature when there is evidence in the certificate
or on the official page. Attending a lecture is **not** a professional
certification — it is `E`.

## `tipo_formacao` (courses) — the format

| Value | Criterion |
|---|---|
| `mooc` | self-paced online course with its own modules and assessment |
| `curso-profissional` | program that **issues** a professional certification (e.g. Google AI Professional Certificate). Not a prep course — it is the credential itself. |
| `especializacao` | deepening program with multiple courses or a capstone project |
| `trilha` | organized sequence of courses with progression (career path, learning track) |
| `bootcamp` | intensive, practical program with a defined timeframe |
| `intensiva` | immersion, academic week or concentrated short course |
| `curso-curto` | short course or workshop (hours, not days) |
| `outro` | format that does not fit above |

Edge cases:
- **Certification prep course** (e.g. AWS, CEH prep): it is still a
  `mooc`/`curso-curto` — what changes is `preparacao_para`.
- **Single-course learning track**: if the institution sells it as a
  track/career path, use `trilha`; if it is a standalone course, use the
  format's type.
- **Weekend immersion**: `intensiva`, not `bootcamp` — a bootcamp
  implies a longer, structured training program.

## `categoria` (events) — the event's nature

| Value | Criterion |
|---|---|
| `competicao` | contest with ranking/prize: hackathon, game jam, marathon, olympiad, ideathon |
| `palestra` | individual lecture or expository session |
| `webinar` | online broadcast organized as an event (includes live podcasts) |
| `exposicao` | fair, show or exhibition |
| `conferencia` | larger gathering with its own program |
| `workshop` | hands-on activity |
| `outro` | does not fit |

Edge cases:
- **Hackathon inside a fair**: category `competicao`, with `evento_pai`
  pointing to the exhibition.
- **Lecture streamed online**: if it was organized as a standalone
  broadcast → `webinar`; if it is a session of a conference/exhibition →
  `palestra` with `evento_pai`.
- **Game jam**: `competicao` (it is a contest with prizes), not workshop.

## `modalidade` (events)

`virtual` (fully online), `presencial` (on site), `hibrido` (on site +
simultaneous broadcast), `desconhecido`.

Rule: modality belongs to the **event**, not the certificate. If the
whole week was hybrid but your specific lecture was on site, the lecture
is `presencial`.

## `custo` and `faixa_preco`

- `gratuito`: course and certificate at no cost.
- `conteudo-gratuito-certificado-pago`: auditable content is free;
  certificate requires payment.
- `pago`: there is a cost to take it and/or for the certificate.

`faixa_preco` (required when cost ≠ gratuito) uses BRL reference values:

| Folder | Rule |
|---|---|
| `ate-50-reais` | up to R$ 50 |
| `50-a-150-reais` | above R$ 50 up to R$ 150 |
| `150-a-400-reais` | above R$ 150 up to R$ 400 |
| `400-a-1000-reais` | above R$ 400 up to R$ 1,000 |
| `acima-de-1000-reais` | above R$ 1,000 |
| `preco-desconhecido` | varies by plan/region or unconfirmed |

Prices change — confirm on the official page and use
`preco-desconhecido` when the price is a variable subscription.

## `duracao` — generated buckets

Raw duration stays in `duracao` (e.g. `24 horas`, `1h30`, `8 cursos`);
buckets are computed by `scripts/build_catalog.py`.

Courses (left-inclusive bounds):

| Bucket | Rule |
|---|---|
| `micro` | up to 2 h |
| `curta` | above 2 h up to 10 h |
| `basica` | above 10 h up to 30 h |
| `intermediaria` | above 30 h up to 60 h |
| `extensa` | above 60 h up to 120 h |
| `longa` | above 120 h |

Events:

| Bucket | Rule |
|---|---|
| `relampago` | up to 1 h |
| `curto` | above 1 h up to 3 h |
| `meio-periodo` | above 3 h up to 5 h |
| `integral` | above 5 h up to 8 h |
| `multidias` | more than 1 day |

Edge cases:
- **Optional modules**: sum only the required workload; if unsure,
  `desconhecido`.
- **Multi-day event**: count total hours or mark `multidias`.
- **"8 cursos"/"3 months"**: not hours — leave `duracao` as is; the index
  falls into `desconhecido`.

## `preparacao_para` — the goal

| Value | Criterion |
|---|---|
| `certificacao-profissional` | prepares for a market certification (AWS, Cisco, Google etc.) |
| `curso-tecnico` | prepares for a technical/vocational course |
| `exame-seletivo` | prepares for an exam or selection process |
| `nenhum` | program with no specific certification goal |
| `desconhecido` | no evidence — use this, do not guess |

`preparacao_alvo` (optional) holds the target credential name
(e.g. `AWS Certified Cloud Practitioner`).

## `evento_pai` — composite events

Activity that happened inside a larger event:

```yaml
evento_pai:
  titulo: "EXPOASA 2024"
  catalogado: false
```

- `titulo`: parent event name as announced.
- `catalogado`: `true` if the parent has its own record in `events/`.
- `null`: standalone activity.

## `certificado` — what was issued

Describe the document type: `certificado-de-conclusao`,
`certificado-de-participacao`, `certificado-de-participacao-vencedor`,
`statement-of-achievement`, `badges` etc. Participation, completion and
prize are different things — record the strongest one the document
proves.

## `status`

- `a-verificar`: metadata extracted from a local document; official URL
  still unconfirmed.
- `verificado`: official link confirmed. Requires `url` filled in.
