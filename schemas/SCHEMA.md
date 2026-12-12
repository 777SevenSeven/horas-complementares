# Record schema

Courses live in `courses/<institution>/<type>/gratuito/<course>/`
(free) or `courses/<institution>/<type>/<cost>/<price-range>/<course>/`
(paid and paid certificate); events in
`events/<category>/<modality>/<cost>/<event>/`. All with three files:

- `metadata.yml` — structured data (source of truth)
- `README.md` — friendly presentation
- `links.md` — official links

This document describes the `metadata.yml` fields. Portuguese version:
[ESQUEMA.md](ESQUEMA.md). Classification rules: [TAXONOMIA.md](../TAXONOMIA.md).

## Required fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique kebab-case slug; equal to the course folder name. |
| `titulo` | string | Course name as published by the institution. |
| `instituicao` | string | Issuing institution or platform (as shown on the certificate). |
| `area` | string | Main area: `programacao`, `web`, `dados-ia`, `seguranca-redes`, `cloud`, `engenharia-software`, `produto-gestao`, `marketing-design`, `outros`. |
| `natureza` | string | `A` (professional market certification), `B` (specialization/long program), `C` (technical course or MOOC with curriculum and assessment), `D` (workshop, bootcamp or immersion), `E` (lecture, webinar or one-off event). |
| `tipo_formacao` | string | Courses only. Format: `mooc`, `curso-profissional`, `especializacao`, `trilha`, `bootcamp`, `intensiva`, `curso-curto`, `outro`. Must equal the `<type>` subfolder. |
| `modalidade` | string | Events only. `virtual`, `presencial`, `hibrido` or `desconhecido`. Must equal the `<modality>` subfolder. |
| `categoria` | string | Events only. `competicao`, `palestra`, `webinar`, `exposicao`, `conferencia`, `workshop` or `outro`. Must equal the `<category>` subfolder. |
| `idioma` | string | Course language: `pt`, `en`, `es`, `desconhecido`. |
| `custo` | string | `gratuito`, `pago` or `conteudo-gratuito-certificado-pago`. |
| `certificado` | string | Nature of the issued certificate (e.g. `certificado-de-conclusao`, `certificado-de-participacao`, `statement-of-achievement`). |
| `url` | string or null | Official course or verification link. `null` when unconfirmed. |
| `status` | string | `a-verificar` or `verificado`. |
| `origem` | list of strings | Source files from the local archive (provenance; not committed). |
| `verificado_em` | date | Date YYYY-MM-DD when the metadata was checked. |

## Optional fields

Fill in only when the information is in the document or on the official
page. When in doubt, omit the field or use `desconhecido`.

| Field | Type | Description |
|---|---|---|
| `faixa_preco` | string | Required when `custo` ≠ `gratuito`; equal to the price subfolder: `ate-50-reais`, `50-a-150-reais`, `150-a-400-reais`, `400-a-1000-reais`, `acima-de-1000-reais` or `preco-desconhecido`. BRL reference values. |
| `duracao` | string | Workload or length (e.g. `24 horas`, `30 minutos`, `8 cursos`). |
| `nivel` | string | Declared level (beginner, intermediate, advanced). |
| `modalidade` | string | `online`, `presencial`, `hibrido`, `desconhecido` (courses may also carry it). |
| `subcategoria` | string | Free refinement inside the area (e.g. `react`, `seo`, `ethical-hacking`). |
| `preparacao_para` | string | Certification goal: `certificacao-profissional`, `curso-tecnico`, `exame-seletivo`, `nenhum` or `desconhecido`. Use `desconhecido` without evidence. |
| `preparacao_alvo` | string | Optional. Target credential name (e.g. `AWS Certified Cloud Practitioner`). |
| `preparatorio_para` | string | What the program prepares for (e.g. certification, role, exam). |
| `avaliacao_pratica` | string | How the practical assessment works. |
| `laboratorio` | boolean | Whether there is a practical lab/environment. |
| `certificado_verificavel` | boolean | Whether the certificate has online verification. |
| `url_credencial` | string | Optional. Link to the maintainer's own credential/verification page for this program (e.g. a Coursera accomplishment record, a Credly badge). `url` points to the course page; this points to *your* proof. |
| `evidence_preview` | string | Optional. Path to a publication-safe certificate preview (redacted, no personal data). Never commit original certificates or PDFs. |
| `evento_pai` | object or null | Events only. `{titulo: string, catalogado: bool}` — the event that hosted the activity; `catalogado: true` if it has its own record in `events/`. `null` if standalone. |
| `pre_requisitos` | string | Declared prerequisites. |
| `concluido_por_mim` | boolean | `true` when the maintainer completed the program. |

## Example

```yaml
id: python-essentials-1
titulo: "Python Essentials 1"
instituicao: "Cisco Networking Academy / OpenEDG"
area: programacao
natureza: C
tipo_formacao: mooc
idioma: en
custo: gratuito
certificado: "statement-of-achievement (student credential)"
url: null
status: a-verificar
origem:
  - "Course Certificates/Python/Python Main/Python_Certificate.pdf"
verificado_em: 2026-12-12
concluido_por_mim: true
subcategoria: python
```

Corresponding location:
`courses/cisco-netacad/mooc/gratuito/python-essentials-1/`

## Rules

- Never include full name, verification codes, QR codes, birth dates or
  certificate images.
- The physical course path is `courses/<institution>/<type>/gratuito/<id>/`
  for free courses or `courses/<institution>/<type>/<cost>/<price-range>/<id>/`
  for the rest — `tipo_formacao`, `custo` and `faixa_preco` in the metadata
  must match the subfolders. Events use
  `events/<category>/<modality>/<cost>/<id>/` (or
  `.../<cost>/<price-range>/<id>/` when paid); `categoria`, `modalidade`,
  `custo` and `faixa_preco` must match the subfolders.
- Events are records with `natureza: E` — same fields, own folder.
- Indexes (`CATALOG.md`, `catalog.json`, `companies/`, `collections/`)
  are generated — do not edit by hand.
