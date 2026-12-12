#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera CATALOG.md e catalog.json a partir de courses/**/metadata.yml.

Uso:  python tools/build_catalog.py
Requer: PyYAML (pip install pyyaml)
"""
import json
import os
import sys
from datetime import date

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSES = os.path.join(ROOT, "courses")

REQUIRED = ["id", "titulo", "instituicao", "area", "natureza", "idioma",
            "custo", "certificado", "url", "status", "origem", "verificado_em"]
AREAS = {"programacao", "web", "dados-ia", "seguranca-redes", "cloud",
         "engenharia-software", "produto-gestao", "marketing-design", "outros"}
NATUREZAS = {"A", "B", "C", "D", "E"}
CUSTOS = {"gratuito", "pago", "conteudo-gratuito-certificado-pago"}
STATUS = {"a-verificar", "verificado"}
CUSTO_DIRS = {"gratuito", "pago", "conteudo-gratuito-certificado-pago", "desconhecido"}


def load_records():
    records, errors = [], []
    for dirpath, _, files in os.walk(COURSES):
        for fn in sorted(files):
            if fn != "metadata.yml":
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            with open(path, encoding="utf-8") as f:
                try:
                    rec = yaml.safe_load(f)
                except yaml.YAMLError as e:
                    errors.append(f"{rel}: YAML inválido — {e}")
                    continue
            if not isinstance(rec, dict):
                errors.append(f"{rel}: não é um mapeamento YAML")
                continue
            for field in REQUIRED:
                if field not in rec:
                    errors.append(f"{rel}: campo obrigatório ausente: {field}")
            if rec.get("area") not in AREAS:
                errors.append(f"{rel}: área inválida '{rec.get('area')}'")
            if rec.get("natureza") not in NATUREZAS:
                errors.append(f"{rel}: natureza inválida '{rec.get('natureza')}'")
            if rec.get("custo") not in CUSTOS:
                errors.append(f"{rel}: custo inválido '{rec.get('custo')}'")
            if rec.get("status") not in STATUS:
                errors.append(f"{rel}: status inválido '{rec.get('status')}'")
            parts = rel.split("/")
            if len(parts) != 5 or parts[2] not in CUSTO_DIRS or parts[3] != rec.get("id"):
                errors.append(f"{rel}: caminho deve ser courses/<instituicao>/<custo>/<id>/metadata.yml")
            if rec.get("url") is None and rec.get("status") == "verificado":
                errors.append(f"{rel}: status verificado sem url")
            ve = rec.get("verificado_em")
            if hasattr(ve, "isoformat"):
                rec["verificado_em"] = ve.isoformat()
            rec["caminho"] = "/".join(parts[:-1]) + "/README.md"
            rec["instituicao_dir"] = parts[1]
            rec["custo_dir"] = parts[2]
            records.append(rec)
    if errors:
        for e in errors:
            print("ERRO:", e, file=sys.stderr)
        sys.exit(1)
    return records


def build_catalog_md(records, generated):
    lines = [
        "# Catálogo",
        "",
        f"Índice gerado automaticamente em {generated}. Não edite à mão — "
        "edite os `metadata.yml` em `courses/` e rode `tools/build_catalog.py`.",
        "",
        "Organização física: `courses/<instituicao>/<custo>/<curso>/` "
        "(`gratuito`, `pago`, `conteudo-gratuito-certificado-pago`).",
        "",
    ]
    by_area = {}
    for rec in records:
        by_area.setdefault(rec["area"], []).append(rec)
    for area in sorted(by_area):
        lines += [f"## {area}", "",
                  "| Curso | Instituição | Natureza | Custo | Status |",
                  "|---|---|---|---|---|"]
        for rec in sorted(by_area[area], key=lambda r: r["titulo"].lower()):
            lines.append(
                f"| [{rec['titulo']}]({rec['caminho']}) | {rec['instituicao']} "
                f"| {rec['natureza']} | {rec['custo']} | {rec['status']} |")
        lines.append("")
    return "\n".join(lines)


def main():
    records = load_records()
    generated = date.today().isoformat()

    catalog = {
        "gerado_em": generated,
        "total": len(records),
        "cursos": [{k: v for k, v in rec.items()
                    if k not in ("_arquivo",)}
                   for rec in sorted(records, key=lambda r: r["id"])],
    }
    with open(os.path.join(ROOT, "catalog.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(os.path.join(ROOT, "CATALOG.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build_catalog_md(records, generated))

    print(f"{len(records)} registros -> CATALOG.md, catalog.json")


if __name__ == "__main__":
    main()
