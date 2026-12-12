# Contribuindo

Horas Complementares é um **portfólio pessoal de aprendizagem**, não um
diretório colaborativo.

Versão em inglês: [CONTRIBUTING.md](CONTRIBUTING.md).

## O que aceitamos

Pull requests que **corrijam ou melhorem registros existentes**:

- Corrigir links oficiais quebrados ou desatualizados;
- Atualizar preços, durações, níveis ou pré-requisitos quando a fonte
  oficial mudou;
- Corrigir erros de instituição ou classificação;
- Melhorar documentação e critérios de classificação;
- Corrigir bugs nos scripts de geração e nos índices.

## O que não aceitamos

- **Novos registros de cursos, eventos ou badges** — cada item
  catalogado é uma conquista pessoal do mantenedor do repositório.
  Registros de terceiros não são adicionados aqui.
- Certificados, PDFs, prints, imagens ou dados pessoais (nome
  completo, CPF, códigos de verificação, QR codes, data de nascimento).

## Ao corrigir um registro

1. Edite o `metadata.yml` da pasta da formação.
2. Edite apenas o `metadata.yml` — o `README.md` e o `links.md` do
   registro são gerados por `scripts/gen_readmes.py`, e `CATALOG.md`,
   `catalog.json`, `companies/` e `collections/` por
   `scripts/build_catalog.py`. Não edite arquivos gerados.
3. Não invente dados. Duração, preço, nível e pré-requisitos só entram
   se constarem no documento ou na página oficial da instituição. Na
   dúvida, omita o campo ou use `desconhecido`.
4. Nomes oficiais de cursos permanecem como a instituição publicou.
   Documentação em inglês; identificadores (`gratuito`, `mooc`,
   `competicao`…) permanecem em slugs em português — veja
   [TAXONOMIA.pt-BR.md](TAXONOMIA.pt-BR.md).
5. Mantenha `concluido_por_mim: true` — cada registro representa uma
   experiência pessoalmente concluída ou vivida pelo mantenedor.
   As evidências de conclusão permanecem privadas.

## Referência de estrutura

Para contexto sobre como os registros são organizados:

- Cursos: `courses/<instituicao>/<tipo>/<custo>/<faixa_preco>/<curso>/`
- Eventos: `events/<categoria>/<modalidade>/<custo>/<evento>/`
- Campos de metadados: [schemas/ESQUEMA.md](schemas/ESQUEMA.md)
- Regras de classificação: [TAXONOMIA.pt-BR.md](TAXONOMIA.pt-BR.md)

## Fluxo

1. Abra um pull request descrevendo o que foi corrigido e a fonte
   utilizada.
2. Um mantenedor revisa e roda `scripts/build_catalog.py` antes do
   merge.
