# Contributing

Thanks for helping keep this catalog open. A Portuguese version is
available at [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md).

## Contribution rules

1. **One folder per program**: free courses in
   `courses/<institution>/<type>/gratuito/<course>/`; paid and paid
   certificate in `courses/<institution>/<type>/<cost>/<price-range>/<course>/`;
   events in `events/<category>/<modality>/<cost>/<event>/` — each with
   `metadata.yml`, `README.md` and `links.md`. Do not edit `CATALOG.md`,
   `catalog.json` or `collections/` — they are generated.
2. **Never commit certificates, PDFs, screenshots or images.** The
   repository carries metadata and official links only.
3. **No personal data**: full name, tax ID, verification code, QR code,
   birth date. `concluido_por_mim: true` is enough.
4. **Do not invent data.** Duration, price, level and prerequisites only
   go in if they appear in the document or on the institution's official
   page. When in doubt, omit the field or use `desconhecido`.
5. Official course names stay as the institution published them.
   Documentation in English; identifiers (`gratuito`, `mooc`, `competicao`…)
   stay in Portuguese slugs — see [TAXONOMIA.md](TAXONOMIA.md).
6. Duplicates (same course in different formats, same event in two
   editions) become a single record.
7. **Events** (lectures, webinars, hackathons, game jams, podcasts) go
   to `events/`, never `courses/` — even when issued by an already
   cataloged institution. Use `evento_pai` when the activity happened
   inside a larger event.

## Choosing the directories

- `<institution>`: slug of the issuing institution (e.g. `google`,
  `cisco-netacad`, `programming-hub`). If the institution does not exist
  yet, create the slug in kebab-case.
- `<type>`: `mooc`, `curso-profissional`, `especializacao`, `trilha`,
  `bootcamp`, `intensiva`, `curso-curto` or `outro` — same as the
  `tipo_formacao` field in `metadata.yml`.
- `<cost>`: `gratuito`, `pago` or `conteudo-gratuito-certificado-pago`.
- `<price-range>` (only when cost ≠ `gratuito`): `ate-50-reais`,
  `50-a-150-reais`, `150-a-400-reais`, `400-a-1000-reais`,
  `acima-de-1000-reais` or `preco-desconhecido`. Must match the
  `faixa_preco` field in `metadata.yml`.
- `<category>` (events): `competicao`, `palestra`, `webinar`,
  `exposicao`, `conferencia`, `workshop` or `outro` — same as the
  `categoria` field in `metadata.yml`.
- `<modality>` (events): `virtual`, `presencial`, `hibrido` or
  `desconhecido` — same as the `modalidade` field in `metadata.yml`.
- `<course>` / `<event>`: unique kebab-case slug — must match the `id`
  field in `metadata.yml`.

## Files in each folder

- `metadata.yml` — source of truth. Fields in
  [schemas/SCHEMA.md](schemas/SCHEMA.md) (Portuguese version:
  [schemas/ESQUEMA.md](schemas/ESQUEMA.md)).
- `README.md` — friendly presentation (can be generated from metadata;
  edit by hand if you want custom text).
- `links.md` — official and verification links. Never include personal
  verification codes or QR codes.

## `companies/`, `collections/` and `badges/`

They are indexes generated from the `metadata.yml` files (badges via
`scripts/import_credly.py`). To contribute, just add the program folder —
maintainers regenerate the indexes.

## Workflow

1. Create the program folder with the three files.
2. Open a pull request describing the metadata source.
3. A maintainer reviews and runs `scripts/build_catalog.py` before
   merging.
