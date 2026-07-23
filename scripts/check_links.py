#!/usr/bin/env python3
"""Check external URLs found in Markdown and the PDF provenance manifest."""

from __future__ import annotations

import argparse
import csv
import re
import ssl
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
URL_PATTERN = re.compile(r"https?://[^\s)>]+")
USER_AGENT = "CONCURSOS-2627-link-check/1.0"


def collect_urls() -> set[str]:
    urls: set[str] = set()
    for document in ROOT.rglob("*.md"):
        urls.update(url.rstrip(".,;") for url in URL_PATTERN.findall(
            document.read_text(encoding="utf-8")
        ))
    with (ROOT / "provas" / "fontes.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        for row in csv.DictReader(handle):
            urls.add(row["origem"])
    return urls


def check(url: str, timeout: float) -> tuple[str, int | None, str]:
    context = ssl.create_default_context()
    headers = {"User-Agent": USER_AGENT}
    request = urllib.request.Request(url, headers=headers, method="HEAD")
    try:
        with urllib.request.urlopen(
            request, timeout=timeout, context=context
        ) as response:
            return url, response.status, "OK"
    except urllib.error.HTTPError as exc:
        if exc.code not in {400, 403, 405, 406, 429, 500, 501}:
            return url, exc.code, "HTTP"
    except (urllib.error.URLError, TimeoutError, OSError):
        pass

    request = urllib.request.Request(
        url, headers={**headers, "Range": "bytes=0-0"}, method="GET"
    )
    try:
        with urllib.request.urlopen(
            request, timeout=timeout, context=context
        ) as response:
            return url, response.status, "OK"
    except urllib.error.HTTPError as exc:
        # Authentication, bot protection and rate limiting still prove a live host.
        state = "PROTEGIDO" if exc.code in {401, 403, 406, 429} else "HTTP"
        return url, exc.code, state
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        detail = str(exc.reason if hasattr(exc, "reason") else exc)
        return url, None, f"TRANSIENTE: {detail}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--workers", type=int, default=8)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    urls = sorted(collect_urls())
    failures = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(check, url, args.timeout): url for url in urls}
        for future in as_completed(futures):
            try:
                url, status, state = future.result()
            except Exception as exc:  # Keep one host failure from aborting the audit.
                url = futures[future]
                status, state = None, f"TRANSIENTE: {exc}"
            print(f"{state:10} {str(status):>4} {url}")
            if state == "HTTP":
                failures += 1
    print(f"\n{len(urls)} URL(s), {failures} falha(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
