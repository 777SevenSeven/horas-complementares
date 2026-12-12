# Contributing

Horas Complementares is a **personal learning portfolio**, not a
collaborative directory. A Portuguese version is available at
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md).

## What we accept

Pull requests that **correct or improve existing records**:

- Fix broken or outdated official links;
- Update prices, durations, levels or prerequisites when the official
  source changed;
- Fix institutional or classification errors;
- Improve documentation and classification criteria;
- Fix bugs in the generation scripts and indexes.

## What we do not accept

- **New course, event or badge records** — every cataloged item is a
  personal achievement of the repository's maintainer. Third-party
  records are not added here.
- Certificates, PDFs, screenshots, images or personal data (full name,
  tax ID, verification codes, QR codes, birth dates).

## When correcting a record

1. Edit only the `metadata.yml`, `README.md` and/or `links.md` of the
   program folder.
2. Do not edit `CATALOG.md`, `catalog.json`, `companies/` or
   `collections/` — they are generated.
3. Do not invent data. Duration, price, level and prerequisites only go
   in if they appear in the document or on the institution's official
   page. When in doubt, omit the field or use `desconhecido`.
4. Official course names stay as the institution published them.
   Documentation is in English; identifiers (`gratuito`, `mooc`,
   `competicao`…) stay in Portuguese slugs — see
   [TAXONOMIA.md](TAXONOMIA.md).
5. Keep `concluido_por_mim: true` — every record represents an
   experience personally completed or attended by the maintainer.
   Completion evidence is kept private.

## Repository layout reference

For context on how records are organized:

- Courses: `courses/<institution>/<type>/<cost>/<price-range>/<course>/`
- Events: `events/<category>/<modality>/<cost>/<event>/`
- Metadata fields: [schemas/SCHEMA.md](schemas/SCHEMA.md) (Portuguese
  version: [schemas/ESQUEMA.md](schemas/ESQUEMA.md))
- Classification rules: [TAXONOMIA.md](TAXONOMIA.md)

## Workflow

1. Open a pull request describing what you corrected and the source
   used.
2. A maintainer reviews and runs `scripts/build_catalog.py` before
   merging.
