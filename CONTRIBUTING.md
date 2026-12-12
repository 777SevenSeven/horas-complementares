# Contribuindo

Obrigado pelo interesse em manter o catálogo aberto.

## Regras de contribuição

1. **Uma pasta por curso** em `courses/<instituicao>/<custo>/<curso>/`,
   contendo `metadata.yml`, `README.md` e `links.md`. Não edite
   `CATALOG.md`, `catalog.json` nem `collections/` — são gerados.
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

## Escolhendo os diretórios

- `<instituicao>`: slug da instituição emissora (ex.: `google`,
  `cisco-netacad`, `programming-hub`). Se a instituição ainda não existir,
  crie o slug em kebab-case.
- `<custo>`: `gratuito`, `pago` ou
  `conteudo-gratuito-certificado-pago`.
- `<curso>`: slug único do curso em kebab-case — deve ser igual ao campo
  `id` do `metadata.yml`.

## Arquivos da pasta do curso

- `metadata.yml` — fonte da verdade. Campos em [ESQUEMA.md](ESQUEMA.md).
- `README.md` — apresentação amigável (pode ser gerada a partir do
  metadata; edite à mão se quiser texto próprio).
- `links.md` — links oficiais e de verificação. Nunca inclua códigos de
  verificação pessoais nem QR codes.

## `companies/` e `collections/`

São índices gerados a partir dos `metadata.yml`. Para contribuições,
basta adicionar a pasta do curso — os mantenedores regeneram os índices.

## Fluxo

1. Crie `courses/<instituicao>/<custo>/<curso>/` com os três arquivos.
2. Abra um pull request descrevendo a fonte dos metadados.
3. Um mantenedor revisa e roda `tools/build_catalog.py` antes do merge.
