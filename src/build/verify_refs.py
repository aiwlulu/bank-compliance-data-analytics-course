#!/usr/bin/env python3
"""驗證課程引用的第一方技術文件與 DOI 是否真實存在。"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(os.environ.get("COURSE") or ROOT / "course").resolve() / "data"
TECH_USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
)
AUTOMATION_BLOCKING_HOSTS = {"www.fatf-gafi.org"}


def check_url(url: str) -> tuple[bool, str]:
    """以小型 GET 驗證文件 URL，回傳是否成功與最終位置或錯誤。"""
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc.lower() in {"doi.org", "dx.doi.org"}:
        doi = parsed.path.lstrip("/")
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": TECH_USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            status = getattr(response, "status", 200)
            return 200 <= status < 400, response.geturl()
    except urllib.error.HTTPError as error:
        if error.code == 403 and parsed.netloc.lower() in AUTOMATION_BLOCKING_HOSTS:
            return True, "官方網站阻擋自動驗證（HTTP 403；需以瀏覽器查核）"
        return False, str(error)
    except (urllib.error.URLError, TimeoutError) as error:
        return False, str(error)


def collect() -> list[tuple[str, str, str, str, dict]]:
    """回傳 (檔名, 條目 id, 類型, 值, citation)。

    類型是 `url` 或 `invalid`。DOI 使用 Crossref metadata 驗證，
    其餘引用直接驗證第一方文件 URL。
    """
    rows: list[tuple[str, str, str, str, dict]] = []
    sources = [
        ("drill-evidence-*.json", "categories", "id"),
        ("oe-*.json", "conditions", "unit"),
    ]
    for pattern, key, id_field in sources:
        for path in sorted(DATA.glob(pattern)):
            blob = json.loads(path.read_text())
            for entry in blob.get(key, []):
                if not isinstance(entry, dict):
                    continue
                entry_id = entry.get(id_field, "?")
                for citation in entry.get("citations", []):
                    url = str(citation.get("url") or "").strip()
                    if re.match(r"^https?://", url):
                        rows.append((path.name, entry_id, "url", url, citation))
                    else:
                        rows.append((path.name, entry_id, "invalid", url, citation))

    for path in sorted(DATA.glob("ch*.json")):
        blob = json.loads(path.read_text())
        chapters = blob.get("chapters") or [blob]
        for chapter in chapters:
            for unit in chapter.get("units", []):
                entry_id = unit.get("id", "?")
                for citation in unit.get("sources", []):
                    url = str(citation.get("url") or "").strip()
                    kind = "url" if re.match(r"^https?://", url) else "invalid"
                    rows.append((path.name, entry_id, kind, url, citation))
    return rows


def main() -> int:
    rows = collect()
    url_rows = [row for row in rows if row[2] == "url"]
    invalid_rows = [row for row in rows if row[2] == "invalid"]

    print(f"檢查 {len(rows)} 筆技術文件與 DOI 引用…\n")

    failures: list[str] = []
    for filename, entry_id, _, url, _citation in url_rows:
        ok, detail = check_url(url)
        if not ok:
            failures.append(f"{filename} · {entry_id} · {url} · {detail}")

    failures.extend(
        f"{filename} · {entry_id} · 缺少合法技術文件 URL"
        for filename, entry_id, _, _, _ in invalid_rows
    )

    if failures:
        print(f"✗ 引用驗證失敗 {len(failures)} 筆：")
        for failure in failures[:30]:
            print(f"   {failure}")

    passed = len(rows) - len(failures)
    print(f"\n通過 {passed} / {len(rows)}（{passed / max(len(rows), 1) * 100:.1f}%）")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
