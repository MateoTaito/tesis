#!/usr/bin/env python3
"""Genera revision/LEDGER.md a partir de citas.bib + los .tex de la tesis.

Emparejamiento cita -> PDF local
  No se hace por nombre de archivo (falla: `bloomquist2011` vive en
  `bloomquist2010.pdf`). Se extrae el texto de las dos primeras páginas del PDF
  con `pdftotext` y se compara el TÍTULO del .bib contra ese texto. Solo se
  propone un PDF cuando la coincidencia de título es fuerte (>= 85% de las
  palabras significativas). El emparejamiento por apellido+año queda como
  sugerencia débil y siempre marcado para confirmar a mano.

Reglas de preservación
  Si LEDGER.md ya existe, las columnas `pdf_local`, `estado` y `nota` se
  conservan para cada clave presente. Regenerar nunca borra verificación hecha
  a mano; solo agrega claves nuevas y refresca `anio` / `capitulos`.

Uso
  python3 revision/build_ledger.py            # merge (preserva verificación)
  python3 revision/build_ledger.py --refresh  # reescribe todo desde cero
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESIS = ROOT / "Entregas taller" / "Escrito_final" / "EntregaFinal_v2"
BIB = TESIS / "citas.bib"
OUT = ROOT / "revision" / "LEDGER.md"
CACHE = ROOT / "revision" / ".pdfindex.json"

SECCIONES = [
    ("Introduccion", TESIS / "Chapters" / "Introduccion.tex"),
    ("Problema", TESIS / "Chapters" / "Problema.tex"),
    ("EstadoArte", TESIS / "Chapters" / "EstadoArte.tex"),
    ("Hipotesis", TESIS / "Chapters" / "Hipotesis.tex"),
    ("Metodologia", TESIS / "Chapters" / "Metodologia.tex"),
    ("Resultados", TESIS / "Chapters" / "Resultados.tex"),
    ("Conclusiones", TESIS / "Chapters" / "Conclusiones.tex"),
    ("ODD", TESIS / "Appendices" / "ODD.tex"),
    ("AppendixTemplate", TESIS / "Appendices" / "AppendixTemplate.tex"),
]

PDF_DIRS = [ROOT / "Papers", ROOT / "Recursos", ROOT / "Docu"]

CITE_RE = re.compile(
    r"\\(?:textcite|parencite|autocite|cite|citep|citet|footcite)"
    r"(?:\[[^\]]*\])*\{([^}]*)\}"
)

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


def parse_bib(path: Path) -> dict[str, dict]:
    text = path.read_text(encoding="utf-8")
    entries: dict[str, dict] = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),", text):
        etype, key = m.group(1).lower(), m.group(2).strip()
        start = m.end()
        depth, i = 1, start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[start : i - 1]
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            name = fm.group(1).lower()
            j = fm.end()
            if j >= len(body):
                continue
            if body[j] == "{":
                d, k = 1, j + 1
                while k < len(body) and d:
                    if body[k] == "{":
                        d += 1
                    elif body[k] == "}":
                        d -= 1
                    k += 1
                val = body[j + 1 : k - 1]
            elif body[j] == '"':
                k = body.index('"', j + 1)
                val = body[j + 1 : k]
            else:
                k = body.find(",", j)
                k = len(body) if k == -1 else k
                val = body[j:k]
            fields[name] = " ".join(val.split())
        entries[key] = {"type": etype, **fields}
    return entries


def parse_chapters() -> dict[str, set[str]]:
    usage: dict[str, set[str]] = {}
    for name, path in SECCIONES:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for m in CITE_RE.finditer(text):
            for key in m.group(1).split(","):
                key = key.strip()
                if key:
                    usage.setdefault(key, set()).add(name)
    return usage


def pdf_pages(p: Path) -> str:
    cache = {}
    if CACHE.exists():
        try:
            cache = json.loads(CACHE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}
    key = str(p)
    mtime = p.stat().st_mtime
    hit = cache.get(key)
    if hit and hit.get("mtime") == mtime:
        return hit["text"]
    try:
        txt = subprocess.run(
            ["pdftotext", "-f", "1", "-l", "2", str(p), "-"],
            capture_output=True, text=True, timeout=60,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return ""
    cache[key] = {"mtime": mtime, "text": txt}
    CACHE.write_text(json.dumps(cache), encoding="utf-8")
    return txt


def match_pdf(entry: dict, pdfs: list[tuple[Path, str, str]]) -> tuple[str, str]:
    """(pdf_local, nota). Determinista y conservador.

    1) DOI: el identificador es único, no hay ambigüedad posible.
    2) Título completo, sin espacios: se exige que TODA la cadena del título
       aparezca en la primera página. Un título completo no se repite por azar,
       a diferencia de coincidir palabra por palabra ("income tax evasion").
    """
    doi = entry.get("doi", "")
    if doi:
        needle = norm(doi.replace("https://doi.org/", ""))
        for _p, rel, text in pdfs:
            if needle and needle in norm(text):
                return rel, "auto: DOI coincide"

    title = entry.get("title", "")
    needle = norm(title)
    if len(needle) >= 25:
        for _p, rel, text in pdfs:
            if needle in norm(text):
                return rel, "auto: título literal"

    return "", ""


def index_pdfs() -> list[tuple[Path, str, str]]:
    out = []
    seen = set()
    for d in PDF_DIRS:
        if not d.exists():
            continue
        for p in sorted(d.rglob("*.pdf")):
            if p in seen:
                continue
            seen.add(p)
            rel = str(p.relative_to(ROOT))
            out.append((p, rel, pdf_pages(p)))
    return out


TABLE_HEAD = (
    "| cita | anio | capitulos | pdf_local | estado | nota |\n"
    "|---|---|---|---|---|---|\n"
)


def read_existing() -> dict[str, dict]:
    if not OUT.exists():
        return {}
    rows = {}
    for line in OUT.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] in ("cita", "---") or set(cells[0]) <= {"-"}:
            continue
        rows[cells[0]] = {
            "pdf_local": "" if cells[3] == "—" else cells[3],
            "estado": cells[4],
            "nota": "" if cells[5] == "—" else cells[5],
        }
    return rows


def cell(s: str) -> str:
    s = (s or "").replace("|", "/").replace("\n", " ").strip()
    return s or "—"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()

    if not BIB.exists():
        print(f"no existe {BIB}", file=sys.stderr)
        return 1

    entries = parse_bib(BIB)
    usage = parse_chapters()
    pdfs = index_pdfs()
    existing = {} if args.refresh else read_existing()

    rows = []
    for key in sorted(entries):
        e = entries[key]
        old = existing.get(key, {})
        if old.get("pdf_local"):
            pdf, snota = old["pdf_local"], ""
        else:
            pdf, snota = match_pdf(e, pdfs)
        rows.append(
            {
                "key": key,
                "anio": e.get("year", ""),
                "caps": ", ".join(sorted(usage.get(key, set()))) or "SIN CITA EN TEXTO",
                "pdf": pdf,
                "estado": old.get("estado") or "PENDIENTE",
                "nota": old.get("nota") or snota,
            }
        )

    huerfanas = sorted(set(usage) - set(entries))
    total = len(rows)
    con_pdf = sum(1 for r in rows if r["pdf"])
    verificadas = sum(1 for r in rows if r["estado"].startswith("VERIFICADA"))
    nunca_citadas = sum(1 for r in rows if r["caps"] == "SIN CITA EN TEXTO")

    L = []
    L.append("# LEDGER — verificación de citas\n\n")
    L.append(
        "Generado por `revision/build_ledger.py`. **Las columnas `pdf_local`, `estado` y `nota` "
        "se preservan al regenerar**: este archivo es donde vive el trabajo de verificación, "
        "no un artefacto desechable.\n\n"
    )
    L.append("## Estados\n\n")
    L.append("- `PENDIENTE` — sin revisar.\n")
    L.append("- `VERIFICADA` — se leyó la fuente y sostiene exactamente lo que el texto le atribuye.\n")
    L.append("- `PARCIAL` — la fuente existe y trata el tema, pero no dice literalmente lo atribuido (matizar el texto).\n")
    L.append("- `NO_ENCONTRADA` — no hay PDF local ni se pudo obtener. El texto debe quedar marcado como no verificado.\n")
    L.append("- `CITA_DUDOSA` — la fuente contradice o no respalda la afirmación. Requiere corrección del texto.\n\n")
    L.append("## Convención de `nota`\n\n")
    L.append(
        "Citar **página o sección exacta** donde está la afirmación (`p. 12`, `§3.2`, `Tabla 4`). "
        "Sin página, la verificación no cuenta como `VERIFICADA`.\n\n"
    )
    L.append("## Resumen\n\n")
    L.append(f"- Citas en el .bib: **{total}**\n")
    L.append(f"- Con PDF local: **{con_pdf}**\n")
    L.append(f"- Verificadas: **{verificadas}**\n")
    L.append(f"- En el .bib pero nunca citadas: **{nunca_citadas}**\n")
    L.append(f"- Citadas en el texto pero ausentes del .bib: **{len(huerfanas)}**\n\n")
    L.append("## Tabla\n\n")
    L.append(TABLE_HEAD)
    for r in rows:
        L.append(
            f"| {r['key']} | {cell(r['anio'])} | {cell(r['caps'])} | {cell(r['pdf'])} "
            f"| {r['estado']} | {cell(r['nota'])} |\n"
        )
    if huerfanas:
        L.append("\n## Huérfanas (citadas sin entrada en citas.bib)\n\n")
        for h in huerfanas:
            L.append(f"- `{h}` — usada en: {', '.join(sorted(usage[h]))}\n")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("".join(L), encoding="utf-8")
    print(f"escrito {OUT.relative_to(ROOT)} — {total} citas, {con_pdf} con PDF, {verificadas} verificadas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
