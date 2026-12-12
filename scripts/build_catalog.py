#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera todos os índices do catálogo a partir dos metadata.yml.

Varre:
  courses/<inst>/<tipo>/gratuito/<curso>/metadata.yml          -> cursos gratuitos
  courses/<inst>/<tipo>/<custo>/<faixa>/<curso>/metadata.yml   -> pagos
  events/<categoria>/<modalidade>/<custo>/<evento>/metadata.yml -> eventos

Gera:
  catalog.json, CATALOG.md
  companies/<instituicao>/README.md
  collections/{areas,custos,precos,tipos,categorias_evento,modalidades,
               preparacao,duracao,idiomas,eventos}/

Uso:  python scripts/build_catalog.py
Requer: PyYAML (pip install pyyaml)
"""
import json
import os
import re
import sys
from datetime import date

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED = ["id", "titulo", "instituicao", "area", "natureza", "idioma",
            "custo", "certificado", "url", "status", "origem", "verificado_em"]
AREAS = {"programacao", "web", "dados-ia", "seguranca-redes", "cloud",
         "engenharia-software", "produto-gestao", "marketing-design", "outros"}
NATUREZAS = {"A", "B", "C", "D", "E"}
CUSTOS = {"gratuito", "pago", "conteudo-gratuito-certificado-pago"}
STATUS = {"a-verificar", "verificado"}
CUSTO_DIRS = {"gratuito", "pago", "conteudo-gratuito-certificado-pago", "desconhecido"}
FAIXAS = {"ate-50-reais", "50-a-150-reais", "150-a-400-reais",
          "400-a-1000-reais", "acima-de-1000-reais", "preco-desconhecido"}
TIPOS = {"bootcamp", "especializacao", "trilha", "mooc",
         "curso-profissional", "intensiva", "curso-curto", "outro"}
MODALIDADES = {"virtual", "presencial", "hibrido", "desconhecido"}
CATEGORIAS_EVENTO = {"competicao", "palestra", "webinar", "exposicao",
                     "conferencia", "workshop", "outro"}
PREPARACAO = {"certificacao-profissional", "curso-tecnico", "exame-seletivo",
              "nenhum", "desconhecido"}

NATUREZA_LABEL = {"A": "A — professional market certification",
                  "B": "B — specialization or long program",
                  "C": "C — technical course or MOOC",
                  "D": "D — workshop, bootcamp or immersion",
                  "E": "E — lecture, webinar or event"}
CUSTO_LABEL = {"gratuito": "Free", "pago": "Paid",
               "conteudo-gratuito-certificado-pago": "Free content, paid certificate"}
FAIXA_LABEL = {"ate-50-reais": "Up to R$ 50", "50-a-150-reais": "R$ 50 to R$ 150",
               "150-a-400-reais": "R$ 150 to R$ 400", "400-a-1000-reais": "R$ 400 to R$ 1,000",
               "acima-de-1000-reais": "Above R$ 1,000",
               "preco-desconhecido": "Price to be confirmed"}
TIPO_LABEL = {"bootcamp": "Bootcamp", "especializacao": "Specialization",
              "trilha": "Learning path", "mooc": "MOOC",
              "curso-profissional": "Professional course",
              "intensiva": "Intensive", "curso-curto": "Short course",
              "outro": "Other"}
MODALIDADE_LABEL = {"virtual": "Virtual", "presencial": "In person",
                    "hibrido": "Hybrid", "desconhecido": "Modality unknown"}
CATEGORIA_EVENTO_LABEL = {"competicao": "Competition", "palestra": "Lecture",
                          "webinar": "Webinar", "exposicao": "Exhibition",
                          "conferencia": "Conference", "workshop": "Workshop",
                          "outro": "Other"}
PREPARACAO_LABEL = {"certificacao-profissional": "Professional certification prep",
                    "curso-tecnico": "Technical course prep",
                    "exame-seletivo": "Exam/selection process prep",
                    "nenhum": "No specific certification goal",
                    "desconhecido": "Goal unknown"}


def load_dir(base, kind, expected_parts, errors, records):
    if not os.path.isdir(base):
        return
    for dirpath, _, files in os.walk(base):
        for fn in sorted(files):
            if fn != "metadata.yml":
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            parts = rel.split("/")
            try:
                rec = yaml.safe_load(open(path, encoding="utf-8"))
            except yaml.YAMLError as e:
                errors.append(f"{rel}: YAML inválido — {e}")
                continue
            if not isinstance(rec, dict):
                errors.append(f"{rel}: não é um mapeamento YAML")
                continue
            for field in REQUIRED:
                if field not in rec:
                    errors.append(f"{rel}: campo obrigatório ausente: {field}")
            for field, allowed in (("area", AREAS), ("natureza", NATUREZAS),
                                   ("custo", CUSTOS), ("status", STATUS)):
                if rec.get(field) not in allowed:
                    errors.append(f"{rel}: {field} inválido '{rec.get(field)}'")
            if kind == "curso":
                if rec.get("tipo_formacao") not in TIPOS:
                    errors.append(f"{rel}: tipo_formacao inválido "
                                  f"'{rec.get('tipo_formacao')}'")
                if len(parts) == 6:
                    ok = (parts[2] in TIPOS and parts[3] == "gratuito"
                          and parts[4] == rec.get("id")
                          and not rec.get("faixa_preco"))
                elif len(parts) == 7:
                    ok = (parts[2] in TIPOS
                          and parts[3] in CUSTO_DIRS - {"gratuito"}
                          and parts[4] in FAIXAS
                          and parts[5] == rec.get("id")
                          and rec.get("faixa_preco") == parts[4])
                else:
                    ok = False
                if not ok:
                    errors.append(f"{rel}: caminho deve ser "
                                  "courses/<inst>/<tipo>/gratuito/<id>/ ou "
                                  "courses/<inst>/<tipo>/<custo>/<faixa>/<id>/")
            if kind == "evento":
                if rec.get("modalidade") not in MODALIDADES:
                    errors.append(f"{rel}: modalidade inválida "
                                  f"'{rec.get('modalidade')}'")
                if rec.get("categoria") not in CATEGORIAS_EVENTO:
                    errors.append(f"{rel}: categoria inválida "
                                  f"'{rec.get('categoria')}'")
                pai = rec.get("evento_pai")
                if pai is not None and not (isinstance(pai, dict)
                                            and isinstance(pai.get("titulo"), str)
                                            and isinstance(pai.get("catalogado"), bool)):
                    errors.append(f"{rel}: evento_pai deve ser null ou "
                                  "{titulo: string, catalogado: bool}")
                if len(parts) == 6:
                    ok = (parts[1] in CATEGORIAS_EVENTO
                          and parts[2] in MODALIDADES
                          and parts[3] == "gratuito"
                          and parts[4] == rec.get("id"))
                elif len(parts) == 7:
                    ok = (parts[1] in CATEGORIAS_EVENTO
                          and parts[2] in MODALIDADES
                          and parts[3] in CUSTO_DIRS - {"gratuito"}
                          and parts[4] in FAIXAS
                          and parts[5] == rec.get("id")
                          and rec.get("faixa_preco") == parts[4])
                else:
                    ok = False
                if not ok:
                    errors.append(f"{rel}: caminho deve ser "
                                  "events/<categoria>/<modalidade>/gratuito/<id>/ ou "
                                  "events/<categoria>/<modalidade>/<custo>/<faixa>/<id>/")
            if rec.get("url") is None and rec.get("status") == "verificado":
                errors.append(f"{rel}: status verificado sem url")
            ve = rec.get("verificado_em")
            if hasattr(ve, "isoformat"):
                rec["verificado_em"] = ve.isoformat()
            rec["tipo"] = kind
            rec["caminho"] = "/".join(parts[:-1]) + "/README.md"
            if kind == "curso":
                rec["instituicao_dir"], rec["tipo_dir"], rec["custo_dir"] = (
                    parts[1], parts[2], parts[3])
                if len(parts) == 7:
                    rec["faixa_preco_dir"] = parts[4]
            if kind == "evento":
                rec["categoria_dir"], rec["modalidade_dir"], rec["custo_dir"] = (
                    parts[1], parts[2], parts[3])
                if len(parts) == 7:
                    rec["faixa_preco_dir"] = parts[4]
            records.append(rec)


def load_records():
    records, errors = [], []
    load_dir(os.path.join(ROOT, "courses"), "curso", None, errors, records)
    load_dir(os.path.join(ROOT, "events"), "evento", None, errors, records)
    if errors:
        for e in errors:
            print("ERRO:", e, file=sys.stderr)
        sys.exit(1)
    return records


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def index_page(title, subtitle, items, groups, outdir):
    lines = [f"# {title}", "", subtitle, ""] if subtitle else [f"# {title}", ""]
    for g in sorted(groups):
        sel = [i for i in items if groups(i)]
        if not sel:
            continue
        lines += [f"## {g}", ""]
        rows = []
        for r in sorted(sel, key=lambda x: x["titulo"].lower()):
            rel = os.path.relpath(os.path.join(ROOT, r["caminho"]), outdir).replace(os.sep, "/")
            tipo = " (event)" if r["tipo"] == "evento" else ""
            rows.append([f"[{r['titulo']}{tipo}]({rel})", r["instituicao"],
                         NATUREZA_LABEL[r["natureza"]].split(" — ")[0], r["status"]])
        lines += table(["Program", "Institution", "Nature", "Status"], rows) + [""]
    return "\n".join(lines)


def parse_hours(d):
    d = (d or "").lower()
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*min", d)
    if m:
        return float(m.group(1).replace(",", ".")) / 60
    m = re.search(r"(\d+)\s*h\s*(\d+)?", d)
    if m:
        return int(m.group(1)) + (int(m.group(2)) / 60 if m.group(2) else 0)
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*horas?", d)
    if m:
        return float(m.group(1).replace(",", "."))
    return None


def dur_bucket(r):
    h = parse_hours(r.get("duracao"))
    if h is None:
        return "desconhecido"
    if r["tipo"] == "evento":
        if h <= 1:
            return "relampago"
        if h <= 3:
            return "curto"
        if h <= 5:
            return "meio-periodo"
        if h <= 8:
            return "integral"
        return "multidias"
    if h <= 2:
        return "micro"
    if h <= 10:
        return "curta"
    if h <= 30:
        return "basica"
    if h <= 60:
        return "intermediaria"
    if h <= 120:
        return "extensa"
    return "longa"


CURSO_DUR_BUCKETS = ["micro", "curta", "basica", "intermediaria",
                     "extensa", "longa", "desconhecido"]
EVENTO_DUR_BUCKETS = ["relampago", "curto", "meio-periodo", "integral",
                      "multidias", "desconhecido"]
DUR_LABEL = {"micro": "Micro — up to 2 h", "curta": "Short — over 2 h, up to 10 h",
             "basica": "Basic — over 10 h, up to 30 h", "intermediaria": "Intermediate — over 30 h, up to 60 h",
             "extensa": "Extensive — over 60 h, up to 120 h", "longa": "Long program — over 120 h",
             "relampago": "Lightning — up to 1 h", "curto": "Short — over 1 h, up to 3 h",
             "meio-periodo": "Half-day — over 3 h, up to 5 h", "integral": "Full-day — over 5 h, up to 8 h",
             "multidias": "Multi-day — over 1 day",
             "desconhecido": "Duration unknown"}


def main():
    records = load_records()
    courses = [r for r in records if r["tipo"] == "curso"]
    events = [r for r in records if r["tipo"] == "evento"]
    generated = date.today().isoformat()

    # catalog.json
    catalog = {"gerado_em": generated, "total": len(records),
               "cursos": len(courses), "eventos": len(events),
               "itens": sorted(records, key=lambda r: r["id"])}
    write(os.path.join(ROOT, "catalog.json"),
          json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")

    # CATALOG.md
    lines = ["# Catálogo", "",
             f"Auto-generated index as of {generated}. Do not edit by hand — "
             "edit the `metadata.yml` files in `courses/` and `events/` and run "
             "`scripts/build_catalog.py`.", "",
             "Physical layout: `courses/<inst>/<type>/gratuito/<course>/` and "
             "`courses/<inst>/<type>/<cost>/<price-range>/<course>/`, plus "
             "`events/<category>/<modality>/<cost>/<event>/`.", ""]
    by_area = {}
    for r in courses:
        by_area.setdefault(r["area"], []).append(r)
    for area in sorted(by_area):
        lines += [f"## {area} (courses)", ""]
        rows = [[f"[{r['titulo']}]({r['caminho']})", r["instituicao"],
                 r["natureza"], TIPO_LABEL.get(r.get("tipo_formacao"), ""),
                 r["custo"], r["status"]]
                for r in sorted(by_area[area], key=lambda x: x["titulo"].lower())]
        lines += table(["Course", "Institution", "Nature", "Type", "Cost", "Status"], rows) + [""]
    if events:
        lines += ["## Eventos", ""]
        rows = [[f"[{r['titulo']}]({r['caminho']})", r["instituicao"],
                 r["natureza"], CATEGORIA_EVENTO_LABEL.get(r.get("categoria"), ""),
                 MODALIDADE_LABEL.get(r.get("modalidade"), ""), r["status"]]
                for r in sorted(events, key=lambda x: x["titulo"].lower())]
        lines += table(["Event", "Institution", "Nature", "Category", "Modality", "Status"], rows) + [""]
    write(os.path.join(ROOT, "CATALOG.md"), "\n".join(lines))

    # companies/
    comp_root = os.path.join(ROOT, "companies")
    for item in os.listdir(comp_root):
        p = os.path.join(comp_root, item)
        if os.path.isdir(p):
            import shutil
            shutil.rmtree(p)
    by_inst = {}
    for r in courses:
        by_inst.setdefault(r.get("instituicao_dir") or r["instituicao"], []).append(r)
    for slug, items in sorted(by_inst.items()):
        L = [f"# {items[0]['instituicao'].split(' / ')[0]}", "",
             f"Institution cataloged in Horas Complementares — {len(items)} program(s).", "",
             "| Program | Area | Nature | Type | Cost | Status |", "|---|---|---|---|---|---|"]
        for r in sorted(items, key=lambda x: x["titulo"].lower()):
            rel = os.path.relpath(os.path.join(ROOT, r["caminho"]),
                                  os.path.join(comp_root, slug)).replace(os.sep, "/")
            L.append(f"| [{r['titulo']}]({rel}) | {r['area']} | {r['natureza']} | "
                     f"{TIPO_LABEL.get(r.get('tipo_formacao'), '')} | {r['custo']} | {r['status']} |")
        L.append("")
        write(os.path.join(comp_root, slug, "README.md"), "\n".join(L))

    # collections/
    col = os.path.join(ROOT, "collections")
    for sub in ("areas", "custos", "precos", "tipos", "categorias_evento",
                "modalidades", "preparacao", "duracao", "idiomas", "destaques"):
        d = os.path.join(col, sub)
        if os.path.isdir(d):
            import shutil
            shutil.rmtree(d)
    all_items = courses + events

    def wcol(sub, fname, content):
        write(os.path.join(col, sub, fname), content)

    for area in sorted({r["area"] for r in all_items}):
        sel = [r for r in all_items if r["area"] == area]
        wcol("areas", area + ".md", _area_page(area, sel, os.path.join(col, "areas")))

    for c in sorted({r["custo"] for r in courses}):
        sel = [r for r in courses if r["custo"] == c]
        wcol("custos", c + ".md", _simple_index(f"Cost: {CUSTO_LABEL[c]}", "", sel,
                                              os.path.join(col, "custos")))
    for f in sorted({r.get("faixa_preco") for r in courses if r.get("faixa_preco")}):
        sel = [r for r in courses if r.get("faixa_preco") == f]
        wcol("precos", f + ".md", _simple_index(f"Price range: {FAIXA_LABEL.get(f, f)}",
                                              "Paid courses and paid certificates by price range.",
                                              sel, os.path.join(col, "precos")))
    for t in sorted({r.get("tipo_formacao") for r in courses}):
        sel = [r for r in courses if r.get("tipo_formacao") == t]
        wcol("tipos", t + ".md", _simple_index(f"Program type: {TIPO_LABEL.get(t, t)}",
                                             "Courses grouped by format.",
                                             sel, os.path.join(col, "tipos"),
                                             key=lambda r: r.get("tipo_formacao")))
    if events:
        for c in sorted({r.get("categoria") for r in events}):
            sel = [r for r in events if r.get("categoria") == c]
            wcol("categorias_evento", c + ".md",
                 _simple_index(f"Event category: {CATEGORIA_EVENTO_LABEL.get(c, c)}",
                               "Events grouped by nature (competition, lecture, exhibition...).",
                               sel, os.path.join(col, "categorias_evento"),
                               key=lambda r: r.get("categoria")))
        for m in sorted({r.get("modalidade") for r in events}):
            sel = [r for r in events if r.get("modalidade") == m]
            wcol("modalidades", m + ".md",
                 _simple_index(f"Modality: {MODALIDADE_LABEL.get(m, m)}",
                               "Events grouped by modality.",
                               sel, os.path.join(col, "modalidades"),
                               key=lambda r: r.get("modalidade")))
        wcol("eventos", "_index.md", _simple_index("Events", "Lectures, webinars, hackathons, game jams and podcasts.",
                                                 events, os.path.join(col, "eventos"),
                                                 key=lambda r: r["instituicao"]))
    for p in sorted({r.get("preparacao_para") for r in courses}):
        sel = [r for r in courses if r.get("preparacao_para") == p]
        wcol("preparacao", (p or "desconhecido") + ".md",
             _simple_index(f"Preparation: {PREPARACAO_LABEL.get(p, p or 'desconhecido')}",
                           "Courses by certification or program goal.",
                           sel, os.path.join(col, "preparacao"),
                           key=lambda r: r.get("preparacao_para")))
    for lang in sorted({r["idioma"] for r in all_items}):
        sel = [r for r in all_items if r["idioma"] == lang]
        wcol("idiomas", lang + ".md", _simple_index(f"Language: {lang}", "", sel,
                                                  os.path.join(col, "idiomas"), key=lambda r: r["idioma"]))
    for b in CURSO_DUR_BUCKETS:
        sel = [r for r in courses if dur_bucket(r) == b]
        wcol("duracao", f"curso-{b}.md",
             _simple_index(f"Courses — duration: {DUR_LABEL[b]}", "", sel,
                           os.path.join(col, "duracao"), key=dur_bucket))
    for b in EVENTO_DUR_BUCKETS:
        sel = [r for r in events if dur_bucket(r) == b]
        wcol("duracao", f"evento-{b}.md",
             _simple_index(f"Events — duration: {DUR_LABEL[b]}", "", sel,
                           os.path.join(col, "duracao"), key=dur_bucket))
    wcol("areas", "_index.md", "# Índice por área\n\nGerado automaticamente por `scripts/build_catalog.py`.\n")

    # collections/destaques/ — curadoria editorial (collections/featured.yml)
    featured_path = os.path.join(col, "featured.yml")
    if os.path.isfile(featured_path):
        fdata = yaml.safe_load(open(featured_path, encoding="utf-8")) or {}
        by_id = {r["id"]: r for r in all_items}
        cat_label = {
            "professional-credentials": "Professional credentials",
            "academic-institutions": "Academic institutions",
            "best-free": "Best free opportunities",
            "bootcamps-competitions": "Bootcamps & competitions",
            "hidden-gems": "Hidden gems",
        }
        picks = fdata.get("featured") or []
        for f in picks:
            if f.get("id") not in by_id:
                print(f"aviso: featured.yml — id desconhecido "
                      f"'{f.get('id')}' (categoria {f.get('categoria')})")
        L = ["# Featured opportunities", "",
             "An editorial selection from the catalog — not a quality "
             "ranking. Every pick carries the reason it was highlighted. "
             "Hidden gems are judged on substance over fame: free or "
             "low-cost access, verifiable credential, real-world "
             "assessment, or a provider most people would not find on "
             "their own. Source: `collections/featured.yml` (edit it, "
             "then run `scripts/build_catalog.py`).", ""]
        seen = set()
        for cat in cat_label:
            items = [f for f in picks
                     if f.get("categoria") == cat and f.get("id") in by_id]
            if not items:
                continue
            L += [f"## {cat_label[cat]}", "",
                  "| Program | Institution | Why featured |", "|---|---|---|"]
            for f in items:
                r = by_id[f["id"]]
                seen.add(f["id"])
                rel = os.path.relpath(os.path.join(ROOT, r["caminho"]),
                                      os.path.join(col, "destaques")).replace(os.sep, "/")
                tipo = " (event)" if r["tipo"] == "evento" else ""
                L.append(f"| [{r['titulo']}{tipo}]({rel}) | {r['instituicao']} "
                         f"| {f.get('motivo', '')} |")
            L.append("")
        wcol("destaques", "index.md", "\n".join(L))

    print(f"{len(records)} itens ({len(courses)} cursos, {len(events)} eventos) -> índices gerados")


def _area_page(area, sel, outdir):
    rows = []
    for r in sorted(sel, key=lambda x: x["titulo"].lower()):
        rel = os.path.relpath(os.path.join(ROOT, r["caminho"]), outdir).replace(os.sep, "/")
        tipo = " (event)" if r["tipo"] == "evento" else ""
        rows.append([f"[{r['titulo']}{tipo}]({rel})", r["instituicao"],
                     r["natureza"], r["status"]])
    return "\n".join([f"# Area: {area}", "", "Programs cataloged in this area.", ""] +
                     table(["Program", "Institution", "Nature", "Status"], rows) + [""])


def _simple_index(title, subtitle, items, outdir, key=None):
    groups = {}
    for r in items:
        groups.setdefault(key(r) if key else "Todos", []).append(r)
    lines = [f"# {title}", ""] + ([subtitle, ""] if subtitle else [])
    for g in sorted(groups):
        lines += [f"## {g}", ""]
        rows = []
        for r in sorted(groups[g], key=lambda x: x["titulo"].lower()):
            rel = os.path.relpath(os.path.join(ROOT, r["caminho"]), outdir).replace(os.sep, "/")
            tipo = " (event)" if r["tipo"] == "evento" else ""
            rows.append([f"[{r['titulo']}{tipo}]({rel})", r["instituicao"],
                         NATUREZA_LABEL[r["natureza"]].split(" — ")[0], r["status"]])
        lines += table(["Program", "Institution", "Nature", "Status"], rows) + [""]
    return "\n".join(lines)


if __name__ == "__main__":
    main()
