#!/usr/bin/env python3
"""用 yt-dlp 抓每支影片的真實中繼資料，寫進 course/data/video-meta.json。

策展 agent 抄下來的長度常有 ±30 秒誤差，觀看數更是隨時在變。建置時會用這個檔
覆寫長度、頻道與觀看數，課程總時長才會準；`make audit` 也靠它查長度區間與觀看數。

用法：
    python3 src/build/fetch_meta.py            # 只補還沒有的
    python3 src/build/fetch_meta.py --refresh  # 全部重抓
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / os.environ.get("COURSE", "course") / "data"
META = DATA / "video-meta.json"

VID = re.compile(r"(?:v=|youtu\.be/)([\w-]{11})")
FIELDS = "%(id)s\t%(duration)s\t%(view_count)s\t%(channel)s\t%(title)s"


def collect_ids() -> list[str]:
    """掃過所有策展資料，收集去重後的 video id（保持出現順序）。"""
    ids: dict[str, None] = {}

    def walk(node) -> None:
        if isinstance(node, dict):
            url = node.get("url")
            if isinstance(url, str) and (m := VID.search(url)):
                ids.setdefault(m.group(1), None)
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for path in sorted(DATA.glob("*.json")):
        if path.name == "video-meta.json":
            continue
        try:
            walk(json.loads(path.read_text()))
        except json.JSONDecodeError as exc:
            print(f"✗ {path.name} 不是合法 JSON：{exc}", file=sys.stderr)
    return list(ids)


def parse_output(vid: str, line: str, error: str) -> dict:
    """把 yt-dlp 的 TSV 正規化；缺少時長代表只拿到部分資料，不能視為成功。"""
    parts = line.split("\t")
    if len(parts) < 5 or parts[0] != vid:
        return {"status": "ERROR", "note": error or "no output"}
    _, dur, views, channel, title = parts[:5]
    if dur in ("NA", "None", ""):
        return {"status": "ERROR", "note": error or "duration unavailable"}
    return {
        "status": "OK",
        "seconds": int(float(dur)),
        "views": int(views) if views.isdigit() else None,
        "channel": channel,
        "title": title,
    }


def build_command(vid: str, cookies_browser: str = "") -> list[str]:
    """建立匿名 yt-dlp 指令；只有明確指定瀏覽器時才附加 cookies。"""
    return [
        "yt-dlp",
        "--no-update",
        "--no-warnings",
        "--skip-download",
        "--ignore-no-formats-error",
        *(["--cookies-from-browser", cookies_browser] if cookies_browser else []),
        "--print",
        FIELDS,
        f"https://www.youtube.com/watch?v={vid}",
    ]


def fetch(vid: str) -> tuple[str, dict]:
    # 預設使用匿名請求。只有使用者明確設定 COOKIES_BROWSER 時才讀取瀏覽器 cookies。
    cookies = os.environ.get("COOKIES_BROWSER", "")
    proc = subprocess.run(
        build_command(vid, cookies),
        capture_output=True,
        text=True,
        timeout=90,
    )
    line = proc.stdout.strip().split("\n")[-1] if proc.stdout.strip() else ""
    err = (proc.stderr or "").strip().split("\n")[-1][:120]
    return vid, parse_output(vid, line, err)


def main() -> int:
    refresh = "--refresh" in sys.argv
    meta = {} if refresh else (json.loads(META.read_text()) if META.exists() else {})

    ids = collect_ids()
    todo = [v for v in ids if v not in meta or meta[v].get("status") != "OK"]
    print(f"影片 {len(ids)} 支，需抓取 {len(todo)} 支")

    with ThreadPoolExecutor(max_workers=3) as pool:
        for i, (vid, info) in enumerate(pool.map(fetch, todo), 1):
            meta[vid] = info
            flag = "✓" if info["status"] == "OK" else "✗"
            print(f"  {flag} [{i}/{len(todo)}] {vid} {info.get('title', info.get('note', ''))[:60]}")

    # 只留還在用的，避免舊資料殘留
    meta = {v: meta[v] for v in ids if v in meta}
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

    ok = sum(1 for v in meta.values() if v.get("status") == "OK")
    total_s = sum(v.get("seconds") or 0 for v in meta.values() if v.get("status") == "OK")
    print(f"→ {META.relative_to(ROOT)}  {ok}/{len(meta)} OK，合計 {total_s // 3600}h {total_s % 3600 // 60}m")
    return 0 if ok == len(meta) else 1


if __name__ == "__main__":
    raise SystemExit(main())
