# Trilhas de estudo

Trilhas são sequências sugeridas de cursos do catálogo, montadas para um
objetivo (ex.: "front-end do zero", "horas complementares em dados").

Cada trilha é uma pasta com um `trilha.yml` descrevendo os passos.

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
```

- `curso`: o `id` do registro (nome da pasta do curso em `courses/`).
- `area`: a área do registro — ajuda a localizar o arquivo, já que a
  organização física é por instituição e custo.
