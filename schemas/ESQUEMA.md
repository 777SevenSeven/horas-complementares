# Esquema do registro

Cursos ficam em `courses/<instituicao>/<tipo>/gratuito/<curso>/` (gratuitos)
ou `courses/<instituicao>/<tipo>/<custo>/<faixa_preco>/<curso>/` (pagos e
certificado pago); eventos em
`events/<categoria>/<modalidade>/<custo>/<evento>/`. Todos com três
arquivos:

- `metadata.yml` — dados estruturados (fonte da verdade)
- `README.md` — apresentação amigável
- `links.md` — links oficiais

Este documento descreve os campos de `metadata.yml`.

## Campos obrigatórios

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | string | Slug único em kebab-case; igual ao nome da pasta do curso. |
| `titulo` | string | Nome do curso como a instituição publicou. |
| `instituicao` | string | Instituição ou plataforma emissora (como aparece no certificado). |
| `area` | string | Área principal: `programacao`, `web`, `dados-ia`, `seguranca-redes`, `cloud`, `engenharia-software`, `produto-gestao`, `marketing-design`, `outros`. |
| `natureza` | string | `A` (certificação profissional de mercado), `B` (especialização/formação longa), `C` (curso técnico ou MOOC com programa e avaliação), `D` (workshop, bootcamp ou imersão), `E` (palestra, webinar ou evento pontual). |
| `tipo_formacao` | string | Apenas cursos. Formato: `mooc`, `curso-profissional`, `especializacao`, `trilha`, `bootcamp`, `intensiva`, `curso-curto`, `outro`. Deve ser igual à subpasta `<tipo>`. |
| `modalidade` | string | Apenas eventos. `virtual`, `presencial`, `hibrido` ou `desconhecido`. Deve ser igual à subpasta `<modalidade>`. |
| `categoria` | string | Apenas eventos. `competicao`, `palestra`, `webinar`, `exposicao`, `conferencia`, `workshop` ou `outro`. Deve ser igual à subpasta `<categoria>`. |
| `evento_pai` | objeto ou null | Apenas eventos. `{titulo: string, catalogado: bool}` — evento que continha a atividade; `catalogado: true` se houver registro próprio em `events/`. `null` se independente. |
| `idioma` | string | Idioma do curso: `pt`, `en`, `es`, `desconhecido`. |
| `custo` | string | `gratuito`, `pago` ou `conteudo-gratuito-certificado-pago`. |
| `certificado` | string | Natureza do certificado emitido (ex.: `certificado-de-conclusao`, `certificado-de-participacao`, `statement-of-achievement`). |
| `url` | string ou null | Link oficial do curso ou de verificação. `null` quando não confirmado. |
| `status` | string | `a-verificar` ou `verificado`. |
| `origem` | lista de strings | Arquivos-fonte do acervo local (proveniência; não commitados). |
| `verificado_em` | data | Data AAAA-MM-DD em que os metadados foram conferidos. |

## Campos opcionais

Preencher somente quando a informação estiver no documento ou na página
oficial. Na dúvida, omitir ou usar `desconhecido`.

| Campo | Tipo | Descrição |
|---|---|---|
| `duracao` | string | Carga horária ou extensão (ex.: `24 horas`, `30 minutos`, `8 cursos`). |
| `nivel` | string | Nível declarado (iniciante, intermediário, avançado). |
| `modalidade` | string | `online`, `presencial`, `hibrido`, `desconhecido`. |
| `subcategoria` | string | Refinamento livre dentro da área (ex.: `react`, `seo`, `ethical-hacking`). |
| `faixa_preco` | string | Obrigatória quando `custo` ≠ `gratuito`; igual ao nome da subpasta de preço: `ate-50-reais`, `50-a-150-reais`, `150-a-400-reais`, `400-a-1000-reais`, `acima-de-1000-reais` ou `preco-desconhecido`. Valores em BRL de referência. |
| `preparatorio_para` | string | O que a formação prepara (ex.: certificação, cargo, prova). |
| `avaliacao_pratica` | string | Como a avaliação prática acontece. |
| `laboratorio` | boolean | Indica se há laboratório/ambiente prático. |
| `certificado_verificavel` | boolean | Indica se o certificado tem verificação online. |
| `url_credencial` | string | Opcional. Link da credencial/verificação do mantenedor para esta formação (ex.: registro de conquista do Coursera, badge do Credly). `url` aponta para a página do curso; este aponta para a *sua* prova. |
| `evidence_preview` | string | Opcional. Caminho de um preview do certificado seguro para publicação (dados pessoais removidos). Nunca commite certificados ou PDFs originais. |
| `preparacao_para` | string | Objetivo de certificação: `certificacao-profissional`, `curso-tecnico`, `exame-seletivo`, `nenhum` ou `desconhecido`. Use `desconhecido` quando não houver evidência. |
| `preparacao_alvo` | string | Opcional. Nome da credencial-alvo (ex.: `AWS Certified Cloud Practitioner`). |
| `pre_requisitos` | string | Pré-requisitos declarados. |
| `concluido_por_mim` | boolean | `true` quando o mantenedor concluiu a formação. |

## Exemplo

```yaml
id: python-essentials-1
titulo: "Python Essentials 1"
instituicao: "Cisco Networking Academy / OpenEDG"
area: programacao
natureza: C
tipo_formacao: mooc
idioma: en
custo: gratuito
certificado: "statement-of-achievement (credencial de estudante)"
url: null
status: a-verificar
origem:
  - "Course Certificates/Python/Python Main/Python_Certificate.pdf"
verificado_em: 2026-12-12
concluido_por_mim: true
subcategoria: python
```

Localização correspondente:
`courses/cisco-netacad/mooc/gratuito/python-essentials-1/`

## Regras

- Nunca incluir nome completo, códigos de verificação, QR codes, datas de
  nascimento ou imagens de certificado.
- O caminho físico do curso é `courses/<instituicao>/<tipo>/gratuito/<id>/`
  para gratuitos ou `courses/<instituicao>/<tipo>/<custo>/<faixa_preco>/<id>/`
  para os demais — `tipo_formacao`, `custo` e `faixa_preco` no metadata devem
  coincidir com as subpastas. Eventos usam
  `events/<categoria>/<modalidade>/<custo>/<id>/` (ou
  `.../<custo>/<faixa>/<id>/` quando pagos); `categoria`, `modalidade`,
  `custo` e `faixa_preco` devem coincidir com as subpastas.
- Eventos são registros com `natureza: E` — mesmos campos, pasta própria.
- Índices (`CATALOG.md`, `catalog.json`, `companies/`, `collections/`)
  são gerados por `scripts/build_catalog.py` — não editar manualmente.
- O `README.md` e o `links.md` de cada registro também são gerados a
  partir do `metadata.yml` por `scripts/gen_readmes.py` — não editar
  manualmente; altere o metadata e rode os dois scripts.
