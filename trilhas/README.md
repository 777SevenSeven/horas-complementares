# Trilhas de estudo

Trilhas são sequências sugeridas de cursos do catálogo, montadas para um
objetivo (ex.: "front-end do zero", "horas complementares em dados").

Cada trilha é uma pasta com um `trilha.yml` descrevendo os passos. A
estrutura abaixo é um exemplo — edite ou crie novas trilhas conforme o
catálogo crescer.

## Formato de `trilha.yml`

```yaml
id: front-end-do-zero
titulo: Front-end do zero
descricao: Caminho sugerido para quem quer horas complementares e base em front-end.
passos:
  - curso: html
    area: web
  - curso: css
    area: web
  - curso: javascript
    area: web
  - curso: responsive-web-design
    area: web
  - curso: javascript-algorithms-e-estruturas-de-dados
    area: programacao
```

- `curso`: o `id` do registro em `courses/<area>/<slug>.yml`.
- `area`: a área do registro (ajuda a localizar o arquivo).
