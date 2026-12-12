#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenera o README.md e o links.md de cada registro a partir do metadata.yml.

Os três arquivos de cada registro (courses/ e events/) são artefatos:
metadata.yml é a fonte da verdade; README.md e links.md são gerados.
Não editar README.md/links.md manualmente — rode este script após
alterar metadados.

Uso:  python scripts/gen_readmes.py
Requer: PyYAML
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml
from build_catalog import (ROOT, NATUREZA_LABEL, CUSTO_LABEL, FAIXA_LABEL,
                           TIPO_LABEL, MODALIDADE_LABEL, CATEGORIA_EVENTO_LABEL,
                           PREPARACAO_LABEL)

STATUS_LABEL = {"verificado": "verified", "a-verificar": "to verify"}
FOOTER = ("\n\n---\n\nFull metadata in [`metadata.yml`](metadata.yml). "
          "No certificate or image is distributed in this repository — "
          "metadata and official links only.\n")


def bullet(label, value):
    return f"- **{label}:** {value}"


def readme_for(rec):
    L = [f"# {rec['titulo']}", ""]
    L.append(bullet("Institution", rec["instituicao"]))
    area = f"`{rec['area']}`"
    if rec.get("subcategoria"):
        area += f" · `{rec['subcategoria']}`"
    L.append(bullet("Area", area))
    L.append(bullet("Nature", NATUREZA_LABEL[rec["natureza"]]))
    if rec["tipo"] == "curso":
        L.append(bullet("Type", TIPO_LABEL.get(rec.get("tipo_formacao"), "")))
    else:
        L.append(bullet("Modality", MODALIDADE_LABEL.get(rec.get("modalidade"), "")))
        L.append(bullet("Category", CATEGORIA_EVENTO_LABEL.get(rec.get("categoria"), "")))
        pai = rec.get("evento_pai")
        if isinstance(pai, dict) and pai.get("titulo"):
            estado = "cataloged" if pai.get("catalogado") else "not cataloged"
            L.append(bullet("Parent event", f"{pai['titulo']} ({estado})"))
    cost = f"{CUSTO_LABEL.get(rec['custo'], rec['custo'])} (`{rec['custo']}`)"
    if rec.get("faixa_preco"):
        cost += f" · {FAIXA_LABEL.get(rec['faixa_preco'], rec['faixa_preco'])}"
    L.append(bullet("Cost", cost))
    if rec.get("duracao"):
        L.append(bullet("Duration", rec["duracao"]))
    L.append(bullet("Language", rec["idioma"]))
    L.append(bullet("Certificate", rec["certificado"]))
    prep = rec.get("preparacao_para", "desconhecido")
    L.append(bullet("Preparation for",
                    PREPARACAO_LABEL.get(prep, "to be confirmed")
                    if prep != "desconhecido" else "to be confirmed"))
    L.append(bullet("Status", f"`{STATUS_LABEL.get(rec['status'], rec['status'])}`"))
    L.append(bullet("Official link", rec.get("url") or "to be verified"))
    if rec.get("url_credencial"):
        L.append(bullet("Credential", rec["url_credencial"]))
    L.append(bullet("Completed by me", "yes" if rec.get("concluido_por_mim") else "no"))
    L.append(bullet("Verified on", rec.get("verificado_em", "to be confirmed")))
    return "\n".join(L) + FOOTER


def links_for(rec):
    L = ["# Links", "", f"- Official: {rec.get('url') or 'to be verified'}"]
    if rec.get("url_credencial"):
        L += ["", f"- Credential: {rec['url_credencial']}"]
    L += ["", "_Verification codes and personal data are not published._", ""]
    return "\n".join(L)


def main():
    count = 0
    for base in ("courses", "events"):
        root = os.path.join(ROOT, base)
        if not os.path.isdir(root):
            continue
        for dirpath, _, files in os.walk(root):
            if "metadata.yml" not in files:
                continue
            rec = yaml.safe_load(open(os.path.join(dirpath, "metadata.yml"),
                                      encoding="utf-8"))
            rec["tipo"] = "curso" if base == "courses" else "evento"
            with open(os.path.join(dirpath, "README.md"), "w",
                      encoding="utf-8", newline="\n") as f:
                f.write(readme_for(rec))
            with open(os.path.join(dirpath, "links.md"), "w",
                      encoding="utf-8", newline="\n") as f:
                f.write(links_for(rec))
            count += 1
    print(f"{count} registros -> README.md e links.md regenerados")


if __name__ == "__main__":
    main()
