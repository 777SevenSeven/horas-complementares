#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Importa badges do perfil público do Credly para badges/.

Uso:  python scripts/import_credly.py [usuario_credly]
Padrão: andre-antonio-da-silva-queiroz

Fonte: endpoint público não oficial
  https://www.credly.com/users/<usuario>/badges.json
Gera: badges/credly/<slug>.yml, badges/catalog.json, badges/README.md
Não copia imagens — usa as URLs oficiais hospedadas pela Credly.
"""
import json
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import date

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "badges", "credly")

# badges que correspondem a registros já catalogados em courses/
CURSO_RELACIONADO = {
    "google-ai-fundamentals": "ai-fundamentals-google",
    "google-ai-for-app-building": "google-ai-professional-certificate",
    "google-ai-for-app-deployment": "google-ai-professional-certificate",
    "google-ai-for-brainstorming-and-planning": "google-ai-professional-certificate",
    "google-ai-for-content-creation": "google-ai-professional-certificate",
    "google-ai-for-data-analysis": "google-ai-professional-certificate",
    "google-ai-for-research-and-insights": "google-ai-professional-certificate",
    "google-ai-for-writing-and-communicating": "google-ai-professional-certificate",
    "english-for-it-1": "english-for-it-1",
    "english-for-it-2": "english-for-it-2",
    "javascript-essentials-1": "javascript-essentials-1",
    "javascript-essentials-2": "javascript-essentials-2",
    "python-essentials-1": "python-essentials-1",
    "python-essentials-2": "python-essentials-2",
    "junior-cybersecurity-analyst-career-path": "junior-cybersecurity-analyst",
    "ethical-hacker": "ethical-hacker-cisco",
    "network-technician-career-path": "network-technician",
}


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def fetch(user):
    url = f"https://www.credly.com/users/{user}/badges.json"
    badges = []
    page = 1
    while True:
        req = urllib.request.Request(f"{url}?page={page}",
                                     headers={"User-Agent": "horas-complementares/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        badges.extend(data["data"])
        meta = data.get("metadata", {})
        if not meta.get("next_page_url") or page >= meta.get("total_pages", 1):
            break
        page += 1
    return badges


def esc(s):
    return '"' + str(s).replace('"', '\\"') + '"'


def main():
    user = sys.argv[1] if len(sys.argv) > 1 else "andre-antonio-da-silva-queiroz"
    today = date.today().isoformat()
    badges = fetch(user)
    print(f"{len(badges)} badges recebidas")

    os.makedirs(OUT, exist_ok=True)
    catalog = []
    for b in badges:
        bt = b["badge_template"]
        slug = slugify(bt["name"])
        issuer = next((e["entity"]["name"] for e in bt["issuer"]["entities"]
                       if e.get("primary")), "desconhecido")
        rec = {
            "id": f"credly-{slug}",
            "titulo": bt["name"],
            "instituicao": issuer,
            "plataforma": "credly",
            "badge_url": f"https://www.credly.com/badges/{b['id']}",
            "template_url": bt.get("url"),
            "imagem_url": bt.get("image_url"),
            "data_emissao": b.get("issued_at_date"),
            "descricao": (bt.get("description") or "").strip() or None,
            "curso_url": bt.get("global_activity_url"),
            "curso_relacionado": CURSO_RELACIONADO.get(slug),
            "origem": "credly-public-profile",
            "verificado_em": today,
        }
        lines = [f"id: {rec['id']}",
                 f"titulo: {esc(rec['titulo'])}",
                 f"instituicao: {esc(rec['instituicao'])}",
                 "plataforma: credly",
                 f"badge_url: {esc(rec['badge_url'])}",
                 f"template_url: {esc(rec['template_url']) if rec['template_url'] else 'null'}",
                 f"imagem_url: {esc(rec['imagem_url']) if rec['imagem_url'] else 'null'}",
                 f"data_emissao: {esc(rec['data_emissao']) if rec['data_emissao'] else 'null'}",
                 f"descricao: {esc(rec['descricao']) if rec['descricao'] else 'null'}",
                 f"curso_url: {esc(rec['curso_url']) if rec['curso_url'] else 'null'}",
                 f"curso_relacionado: {rec['curso_relacionado'] or 'null'}",
                 f"origem: credly-public-profile",
                 f"verificado_em: {today}",
                 "concluido_por_mim: true"]
        with open(os.path.join(OUT, slug + ".yml"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")
        catalog.append(rec)

    with open(os.path.join(ROOT, "badges", "catalog.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"gerado_em": today, "perfil": user, "total": len(catalog),
                   "badges": catalog}, f, ensure_ascii=False, indent=2)
        f.write("\n")

    md = ["# Badges Credly", "",
          f"Índice gerado em {today} a partir do perfil público "
          f"[credly.com/users/{user}](https://www.credly.com/users/{user}).", "",
          "Badges digitais não são cursos: representam marcos dentro de "
          "programas de formação. Quando uma badge corresponde a um curso "
          "catalogado, o campo `curso_relacionado` aponta para ele.", "",
          "| Badge | Instituição | Emissão | Curso relacionado |",
          "|---|---|---|---|"]
    for rec in sorted(catalog, key=lambda r: r["titulo"].lower()):
        rel = rec["curso_relacionado"] or "—"
        md.append(f"| [{rec['titulo']}](credly/{slugify(rec['titulo'])}.yml) | "
                  f"{rec['instituicao']} | {rec['data_emissao'] or '—'} | {rel} |")
    md.append("")
    with open(os.path.join(ROOT, "badges", "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md))

    print(f"badges/catalog.json e badges/README.md gerados ({len(catalog)} badges)")


if __name__ == "__main__":
    main()
