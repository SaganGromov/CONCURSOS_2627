#!/usr/bin/env python3
"""Validate local links, PDF provenance and checksums."""

from __future__ import annotations

import csv
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def validate_local_links() -> list[str]:
    errors: list[str] = []
    for document in ROOT.rglob("*.md"):
        text = document.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue
            resolved = (document.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"link local inexistente: {document.relative_to(ROOT)} -> "
                    f"{target}"
                )
    return errors


def load_provenance() -> tuple[set[Path], list[str]]:
    errors: list[str] = []
    manifest = ROOT / "provas" / "fontes.csv"
    listed: set[Path] = set()
    with manifest.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        expected = {"arquivo", "origem", "data_acesso", "descricao"}
        if set(reader.fieldnames or []) != expected:
            errors.append(f"cabeçalho inválido em {manifest.relative_to(ROOT)}")
            return listed, errors
        for line, row in enumerate(reader, start=2):
            relative = Path("provas") / row["arquivo"]
            listed.add(relative)
            if not row["origem"].startswith("https://"):
                errors.append(f"origem não HTTPS em fontes.csv:{line}")
            if not (ROOT / relative).is_file():
                errors.append(f"arquivo do manifesto ausente: {relative}")
    return listed, errors


def validate_pdfs(listed: set[Path]) -> list[str]:
    errors: list[str] = []
    actual = {
        path.relative_to(ROOT)
        for path in (ROOT / "provas" / "originais").rglob("*.pdf")
    }
    for path in sorted(actual):
        full = ROOT / path
        if full.stat().st_size < 1_000:
            errors.append(f"PDF pequeno demais: {path}")
        with full.open("rb") as handle:
            if handle.read(5) != b"%PDF-":
                errors.append(f"assinatura PDF inválida: {path}")
    for path in sorted(actual - listed):
        errors.append(f"PDF sem proveniência: {path}")
    for path in sorted(listed - actual):
        errors.append(f"manifesto aponta PDF inexistente: {path}")
    return errors


def validate_checksums() -> list[str]:
    errors: list[str] = []
    checksum_file = ROOT / "provas" / "SHA256SUMS"
    if not checksum_file.exists():
        return ["provas/SHA256SUMS não existe"]
    seen: set[Path] = set()
    for line_number, line in enumerate(
        checksum_file.read_text(encoding="ascii").splitlines(), start=1
    ):
        parts = line.split(maxsplit=1)
        if len(parts) != 2:
            errors.append(f"linha inválida em SHA256SUMS:{line_number}")
            continue
        expected, relative_text = parts
        relative = Path(relative_text.lstrip("*"))
        full = ROOT / "provas" / relative
        seen.add(Path("provas") / relative)
        if not full.is_file():
            errors.append(f"arquivo de checksum ausente: {relative}")
            continue
        digest = hashlib.sha256(full.read_bytes()).hexdigest()
        if digest != expected:
            errors.append(f"checksum divergente: {relative}")
    pdfs = {
        path.relative_to(ROOT)
        for path in (ROOT / "provas" / "originais").rglob("*.pdf")
    }
    for missing in sorted(pdfs - seen):
        errors.append(f"PDF sem checksum: {missing}")
    return errors


def main() -> int:
    listed, errors = load_provenance()
    errors += validate_local_links()
    errors += validate_pdfs(listed)
    errors += validate_checksums()
    if errors:
        for error in errors:
            print(f"ERRO: {error}")
        print(f"\n{len(errors)} erro(s).")
        return 1
    pdf_count = len(listed)
    md_count = len(list(ROOT.rglob("*.md")))
    print(f"OK: {md_count} documentos Markdown e {pdf_count} PDFs validados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
