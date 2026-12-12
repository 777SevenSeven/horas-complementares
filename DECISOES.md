# Decisões fundadoras

Este documento registra as decisões de arquitetura do catálogo, tomadas a
partir do acervo pessoal de certificados. Ele vale para todo o repositório.

## 1. O produto é um catálogo, e o acervo é a semente

O repositório público descreve oportunidades de formação: instituição, custo,
duração, nível, natureza do certificado e link oficial. O fato de o
mantenedor ter concluído um curso entra como um campo (`concluido_por_mim`),
não como a organização do projeto. Quem chega consegue filtrar e escolher o
que estudar. A trajetória aparece como curadoria, não como uma parede de
diplomas.

## 2. O nome é Horas Complementares

- Repositório: `horas-complementares`
- Subtítulo: catálogo aberto de formação em tecnologia.

O nome fala com quem precisa de horas complementares na graduação e, ao
mesmo tempo, cabe para quem está montando currículo, mudando de área ou
buscando uma especialização.

## 3. O repositório público leva metadados e links oficiais

Nenhum PDF, print ou imagem de certificado entra no Git. Alguns arquivos do
acervo original trazem nome completo no título, códigos de verificação no
nome do arquivo e prováveis QR codes. Metadado + link oficial resolve a
privacidade, evita problema de direito de imagem dos modelos das instituições
e permite que outra pessoa contribua sem enviar o diploma dela.

## 4. Fora do catálogo

Ficam de fora, por decisão:

- `Documentos Pessoais`, `codigoUnicoNotion`, `agenda`, `Reflexões` e
  `Linkedin` (documentos pessoais e códigos de backup);
- `Personal-Improvement/StoryTelling/Declaração Matrícula.pdf` — documento
  acadêmico colocado no meio dos certificados;
- `Simulated Works` (Bob-IBM) — material simulado ao lado de certificados
  reais enfraquece o catálogo;
- Oficinas culturais (ursinhos de pelúcia, ecobags, pintura em ecobags,
  voluntariado "Quanto amor você tem para dar?") — úteis para a graduação,
  fora do escopo de formação em tecnologia;
- Eventos lúdicos não tecnológicos (Encontros Board Games UTFPR) e divulgação
  científica geral (Pint of Science);
- O badge do LeetCode (`baixados.png`), até existir um registro com link
  oficial.

Hackathon, game jam e palestras de tecnologia entram, classificados como
evento (natureza `E`).

## 5. Eixo físico e eixos de filtro

Cada curso tem uma área principal, que vira a pasta em `courses/`. Preço,
duração, instituição, nível, idioma e certificação-alvo são campos, não
pastas duplicadas.

| Área | Reúne |
|---|---|
| `programacao` | Python, C/C++, fundamentos, algoritmos |
| `web` | Front-end, JavaScript, React, Angular, Next.js, WordPress |
| `dados-ia` | Data, machine learning, IA generativa, prompt |
| `seguranca-redes` | Cybersecurity, ethical hacking, OSINT, blockchain, redes |
| `cloud` | Azure e o que mais aparecer |
| `engenharia-software` | QA, engenharia de software, back-end |
| `produto-gestao` | Administração, projetos, atendimento, liderança |
| `marketing-design` | Ads, SEO, growth, UI/UX, design gráfico |
| `outros` | Finanças, sustentabilidade, idiomas, comunicação |

## 6. Natureza da formação

Campo `natureza`, separado da área:

- `A` — certificação profissional de mercado
- `B` — especialização ou formação longa
- `C` — curso técnico ou MOOC com programa e avaliação
- `D` — workshop, bootcamp ou imersão
- `E` — palestra, webinar ou evento pontual (hackathon, game jam, podcast)

Participação em palestra não equivale a certificação profissional. Nada é
promovido de categoria sem evidência no documento ou na página oficial.

## 7. Um registro por curso, em YAML, com índices gerados

- Fonte da verdade: `courses/<area>/<slug>.yml`
- Índices gerados: `CATALOG.md` e `catalog.json`

Um arquivo por curso reduz conflito quando outra pessoa abre um pull request.
Os seis módulos fluencIA e o par jpeg/jfif do DevEmDobro viram um registro
cada (os módulos) e um único registro (o par de formatos).

Campos obrigatórios: `id`, `titulo`, `instituicao`, `area`, `natureza`,
`idioma`, `custo`, `certificado`, `url`, `status`, `origem`, `verificado_em`.

Custo usa três valores: `gratuito`, `pago`,
`conteudo-gratuito-certificado-pago`.

Campos opcionais, preenchidos só quando dá para sustentar: `duracao`,
`nivel`, `modalidade`, `subcategoria`, `preparatorio_para`,
`avaliacao_pratica`, `laboratorio`, `certificado_verificavel`,
`pre_requisitos` e `concluido_por_mim`. O que não estiver no documento ou
na página oficial fica `desconhecido` ou é omitido. Sem duração, preço ou
link inventados.

## 8. O que identifica a pessoa não entra no registro

Sem nome completo, sem código de verificação, sem QR code, sem data de
nascimento, sem print. `concluido_por_mim: true` basta para o portfólio.

## 9. Primeira versão

O catálogo navegável no GitHub: README, esquema, `CONTRIBUTING.md`, os
registros extraídos e os índices gerados. Trilhas de estudo ficam como
pastas vazias com um exemplo, para a estrutura existir. Interface web,
ranking e métricas ficam para quando o catálogo estiver confiável.

## 10. Extração local, publicação só do que é público

Cada certificado foi lido localmente para preencher a ficha. No repositório
vai título, instituição e link. `status` começa como `a-verificar` até a URL
oficial ser confirmada. Duplicatas óbvias (mesmo evento em dois formatos)
viram um único item.

## 11. Português e licença

Documentação em português, licença CC BY 4.0 para o catálogo. O público é a
comunidade brasileira. Nomes oficiais de cursos permanecem como a
instituição os publicou. A licença cobre a curadoria (texto e metadados).
Modelos de certificado das empresas não entram no repositório.

## 12. Git local primeiro

O Git local nasce com estas decisões escritas. Push só quando pedido. O
primeiro commit inclui este registro em `DECISOES.md`. Nada vai para o
GitHub remoto antes de autorização.

## Adendo — biblioteca documental (reestruturação)

O catálogo migrou de `courses/<area>/<slug>.yml` para uma biblioteca
documental navegável:

```
courses/<instituicao>/<custo>/<curso>/
    README.md        apresentação amigável do curso
    metadata.yml     dados estruturados (fonte da verdade)
    links.md         links oficiais
```

- A organização física é **instituição → custo → curso**. Área, natureza,
  duração, idioma e status continuam sendo campos de filtro e índices
  gerados, não pastas.
- `companies/<instituicao>/README.md` funciona como diretório de
  instituições, listando as formações catalogadas de cada uma.
- `collections/` concentra índices navegáveis gerados: `areas/`, `custos/`,
  `duracao/`, `idiomas/` e `trilhas/`.
- **Certificados, PDFs e imagens continuam fora do Git** (decisão 3
  mantida). Cada curso tem apenas metadados e links oficiais.
- `catalog.json` e `CATALOG.md` seguem gerados por
  `tools/build_catalog.py`.
- **Badges digitais** ficam em `badges/credly/`, separadas dos cursos:
  marcos dentro de programas de formação, não formações em si. São
  importadas do perfil público do Credly por `tools/import_credly.py`
  (endpoint público não oficial — usado como fonte complementar, nunca
  como dependência do catálogo). Imagens são referenciadas por URL
  oficial, não copiadas para o Git.
