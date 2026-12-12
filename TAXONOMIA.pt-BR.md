# Taxonomia

Versão em inglês: [TAXONOMIA.md](TAXONOMIA.md).

Referência oficial para classificar formações e eventos no catálogo.
Quando dois critérios parecerem se aplicar, use este documento para decidir.
Em caso de dúvida real, prefira `desconhecido`/`outro` e registre a dúvida
no pull request — nunca invente classificação.

## Os três eixos independentes

Cada registro responde a três perguntas diferentes. Não os confunda:

| Eixo | Pergunta | Onde vive |
|---|---|---|
| `natureza` | O que o certificado comprova? | metadado + índice |
| `tipo_formacao` / `categoria` | Qual o formato da experiência? | pasta física |
| `preparacao_para` | Para qual credencial ela prepara? | metadado + índice |

Um curso pode ser `natureza: C` (MOOC com avaliação), `tipo_formacao: mooc`
e `preparacao_para: certificacao-profissional` ao mesmo tempo — são
dimensões distintas.

## `natureza` — o que o documento comprova

| Código | Significado |
|---|---|
| `A` | certificação profissional de mercado (credencial com valor de mercado) |
| `B` | especialização ou formação longa |
| `C` | curso técnico ou MOOC com programa e avaliação |
| `D` | workshop, bootcamp ou imersão |
| `E` | palestra, webinar ou evento pontual |

Regra: só promova a natureza quando houver evidência no certificado ou na
página oficial. Participação em palestra **não** é certificação
profissional — é `E`.

## `tipo_formacao` (cursos) — o formato

| Valor | Critério |
|---|---|
| `mooc` | curso online auto-instrucional, com módulos e avaliação próprios |
| `curso-profissional` | programa que **emite** certificação profissional (ex.: Google AI Professional Certificate). Não é um curso preparatório — é a própria credencial. |
| `especializacao` | programa de aprofundamento com múltiplos cursos ou projeto integrador |
| `trilha` | sequência organizada de cursos com progressão (career path, trilha de conhecimento) |
| `bootcamp` | formação intensiva, prática e com prazo definido |
| `intensiva` | imersão, semana acadêmica ou minicurso concentrado |
| `curso-curto` | curso ou oficina de curta duração (horas, não dias) |
| `outro` | formato que não se encaixa acima |

Casos de borda:
- **Curso preparatório para certificação** (ex.: preparatório AWS, CEH):
  continua sendo `mooc`/`curso-curto` — o que muda é `preparacao_para`.
- **Trilha de conhecimento com um único curso**: se a instituição a vende
  como trilha/carreira, use `trilha`; se é um curso isolado, use o tipo do
  formato.
- **Imersão de fim de semana**: `intensiva`, não `bootcamp` — bootcamp
  implica programa formativo mais longo e estruturado.

## `categoria` (eventos) — a natureza do evento

| Valor | Critério |
|---|---|
| `competicao` | disputa com ranking/premiação: hackathon, game jam, maratona, olimpíada, ideathon |
| `palestra` | apresentação ou sessão expositiva individual |
| `webinar` | transmissão online organizada como evento (inclui podcast ao vivo) |
| `exposicao` | feira, mostra ou exposição |
| `conferencia` | encontro maior com programação própria |
| `workshop` | atividade prática/oficina |
| `outro` | não se encaixa |

Casos de borda:
- **Hackathon dentro de uma feira**: categoria `competicao`, com
  `evento_pai` apontando para a exposição.
- **Palestra transmitida online**: se foi organizada como transmissão
  independente → `webinar`; se é uma sessão de congresso/exposição →
  `palestra` com `evento_pai`.
- **Game jam**: `competicao` (é uma disputa com premiação), não workshop.

## `modalidade` (eventos)

`virtual` (totalmente online), `presencial` (no local), `hibrido`
(presencial + transmissão simultânea), `desconhecido`.

Regra: a modalidade é a do **evento**, não do certificado. Se a semana
inteira foi híbrida mas sua palestra específica foi presencial, a
palestra é `presencial`.

## `custo` e `faixa_preco`

- `gratuito`: curso e certificado sem custo.
- `conteudo-gratuito-certificado-pago`: conteúdo auditável grátis;
  certificado exige pagamento.
- `pago`: há custo para cursar e/ou certificado.

`faixa_preco` (obrigatória quando custo ≠ gratuito) usa valores de
referência em BRL:

| Pasta | Regra |
|---|---|
| `ate-50-reais` | até R$ 50 |
| `50-a-150-reais` | acima de R$ 50 até R$ 150 |
| `150-a-400-reais` | acima de R$ 150 até R$ 400 |
| `400-a-1000-reais` | acima de R$ 400 até R$ 1.000 |
| `acima-de-1000-reais` | acima de R$ 1.000 |
| `preco-desconhecido` | varia por plano/região ou não confirmado |

Preços mudam — confirme na página oficial e use `preco-desconhecido`
quando o valor for assinatura variável.

## `duracao` — faixas geradas

A duração bruta fica em `duracao` (ex.: `24 horas`, `1h30`, `8 cursos`);
as faixas são calculadas por `scripts/build_catalog.py`.

Cursos (limites inclusivos à esquerda):

| Faixa | Regra |
|---|---|
| `micro` | até 2 h |
| `curta` | acima de 2 h até 10 h |
| `basica` | acima de 10 h até 30 h |
| `intermediaria` | acima de 30 h até 60 h |
| `extensa` | acima de 60 h até 120 h |
| `longa` | acima de 120 h |

Eventos:

| Faixa | Regra |
|---|---|
| `relampago` | até 1 h |
| `curto` | acima de 1 h até 3 h |
| `meio-periodo` | acima de 3 h até 5 h |
| `integral` | acima de 5 h até 8 h |
| `multidias` | mais de 1 dia |

Casos de borda:
- **Módulos opcionais**: some apenas a carga obrigatória; se incerto,
  `desconhecido`.
- **Evento de vários dias**: conte horas totais ou marque `multidias`.
- **"8 cursos"/"3 meses"**: não é hora — deixe `duracao` como está; o
  índice cai em `desconhecido`.

## `preparacao_para` — o objetivo

| Valor | Critério |
|---|---|
| `certificacao-profissional` | prepara para certificação de mercado (AWS, Cisco, Google etc.) |
| `curso-tecnico` | prepara para curso técnico/profissionalizante |
| `exame-seletivo` | prepara para prova ou processo seletivo |
| `nenhum` | formação sem certificação-alvo específica |
| `desconhecido` | sem evidência — use este, não adivinhe |

`preparacao_alvo` (opcional) guarda o nome da credencial-alvo
(ex.: `AWS Certified Cloud Practitioner`).

## `evento_pai` — eventos compostos

Atividade que aconteceu dentro de um evento maior:

```yaml
evento_pai:
  titulo: "EXPOASA 2024"
  catalogado: false
```

- `titulo`: nome do evento pai como foi divulgado.
- `catalogado`: `true` se o evento pai tem registro próprio em `events/`.
- `null`: atividade independente.

## `certificado` — o que foi emitido

Descreva o tipo de documento: `certificado-de-conclusao`,
`certificado-de-participacao`, `certificado-de-participacao-vencedor`,
`statement-of-achievement`, `badges` etc. Participação, conclusão e
premiação são coisas diferentes — registre a mais forte que o documento
comprova.

## `status`

- `a-verificar`: metadados extraídos de documento local; falta confirmar
  URL oficial.
- `verificado`: link oficial confirmado. Requer `url` preenchida.
