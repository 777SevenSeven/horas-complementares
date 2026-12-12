# Contribuindo

Obrigado pelo interesse em manter o catálogo aberto.

## Regras de contribuição

1. **Um arquivo YAML por curso** em `courses/<area>/<slug>.yml`. Não edite
   `CATALOG.md` nem `catalog.json` — eles são gerados.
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
   datas de emissão) viram um único registro — liste as origens em
   `origem` quando fizer sentido.

## Escolhendo a área

Use a tabela de áreas em [DECISOES.md](DECISOES.md). Em dúvida, prefira a
área principal do conteúdo, não a pasta de origem do certificado.

## Campos

Obrigatórios: `id`, `titulo`, `instituicao`, `area`, `natureza`, `idioma`,
`custo`, `certificado`, `url`, `status`, `origem`, `verificado_em`.

Opcionais: `duracao`, `nivel`, `modalidade`, `subcategoria`,
`preparatorio_para`, `avaliacao_pratica`, `laboratorio`,
`certificado_verificavel`, `pre_requisitos`, `concluido_por_mim`.

- `id`: slug único em kebab-case, igual ao nome do arquivo.
- `natureza`: `A`, `B`, `C`, `D` ou `E` (ver README).
- `custo`: `gratuito`, `pago` ou `conteudo-gratuito-certificado-pago`.
- `url`: link oficial do curso ou da página de verificação. `null` quando
  não houver link confirmado — nesse caso `status: a-verificar`.
- `status`: `a-verificar` ou `verificado`.
- `origem`: lista de arquivos-fonte do acervo (proveniência local, não
  commitada).
- `verificado_em`: data (AAAA-MM-DD) em que os metadados foram conferidos.

## Fluxo

1. Crie `courses/<area>/<slug>.yml` seguindo um registro existente.
2. Abra um pull request descrevendo a fonte dos metadados.
3. Um mantenedor revisa e regenera os índices antes do merge.
