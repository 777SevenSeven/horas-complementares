# Contribuindo

Obrigado pelo interesse em manter o catálogo aberto.

Versão em inglês: [CONTRIBUTING.md](CONTRIBUTING.md).

## Regras de contribuição

1. **Uma pasta por formação**: cursos gratuitos em
   `courses/<instituicao>/<tipo>/gratuito/<curso>/`; pagos e certificado
   pago em `courses/<instituicao>/<tipo>/<custo>/<faixa_preco>/<curso>/`;
   eventos em `events/<categoria>/<modalidade>/<custo>/<evento>/` —
   cada uma com
   `metadata.yml`, `README.md` e `links.md`. Não edite `CATALOG.md`,
   `catalog.json` nem `collections/` — são gerados.
2. **Nunca envie certificados, PDFs, prints ou imagens.** O repositório leva
   metadados e links oficiais apenas.
3. **Não inclua dados pessoais**: nome completo, CPF, código de verificação,
   QR code, data de nascimento. `concluido_por_mim: true` é suficiente.
4. **Não invente dados.** Duração, preço, nível e pré-requisitos só entram
   se constarem no documento ou na página oficial da instituição. Na
   dúvida, omita o campo ou use `desconhecido`.
5. Nomes oficiais de cursos permanecem como a instituição publicou.
   Documentação e descrições em português.
6. Duplicatas (mesmo curso em formatos diferentes, mesmo evento em duas
   emissões) viram um único registro.
7. **Eventos** (palestras, webinars, hackathons, game jams, podcasts) vão
   para `events/`, nunca para `courses/` — mesmo quando emitidos por uma
   instituição já catalogada.

## Escolhendo os diretórios

- `<instituicao>`: slug da instituição emissora (ex.: `google`,
  `cisco-netacad`, `programming-hub`). Se a instituição ainda não existir,
  crie o slug em kebab-case.
- `<tipo>`: `mooc`, `curso-profissional`, `especializacao`, `trilha`,
  `bootcamp`, `intensiva`, `curso-curto` ou `outro` — igual ao campo
  `tipo_formacao` do `metadata.yml`.
- `<custo>`: `gratuito`, `pago` ou
  `conteudo-gratuito-certificado-pago`.
- `<faixa_preco>` (só para custo ≠ `gratuito`): `ate-50-reais`,
  `50-a-150-reais`, `150-a-400-reais`, `400-a-1000-reais`,
  `acima-de-1000-reais` ou `preco-desconhecido`. Deve ser igual ao campo
  `faixa_preco` do `metadata.yml`.
- `<categoria>` (eventos): `competicao`, `palestra`, `webinar`,
  `exposicao`, `conferencia`, `workshop` ou `outro` — igual ao campo
  `categoria` do `metadata.yml`.
- `<modalidade>` (eventos): `virtual`, `presencial`, `hibrido` ou
  `desconhecido` — igual ao campo `modalidade` do `metadata.yml`.
- `<curso>` / `<evento>`: slug único em kebab-case — deve ser igual ao
  campo `id` do `metadata.yml`.

## Arquivos da pasta

- `metadata.yml` — fonte da verdade. Campos em
  [schemas/ESQUEMA.md](schemas/ESQUEMA.md).
- `README.md` — apresentação amigável (pode ser gerada a partir do
  metadata; edite à mão se quiser texto próprio).
- `links.md` — links oficiais e de verificação. Nunca inclua códigos de
  verificação pessoais nem QR codes.

## `companies/`, `collections/` e `badges/`

São índices gerados a partir dos `metadata.yml` (badges via
`scripts/import_credly.py`). Para contribuições, basta adicionar a pasta
da formação — os mantenedores regeneram os índices.

## Fluxo

1. Crie a pasta da formação com os três arquivos.
2. Abra um pull request descrevendo a fonte dos metadados.
3. Um mantenedor revisa e roda `scripts/build_catalog.py` antes do merge.
