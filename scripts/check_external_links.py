#!/usr/bin/env python3
"""DS 自学指南外部链接定期巡检脚本（零第三方依赖）。

用法：
  python scripts/check_external_links.py
  python scripts/check_external_links.py --summary "$GITHUB_STEP_SUMMARY" --fail-on-broken
"""

from __future__ import annotations

import argparse
import concurrent.futures
import pathlib
import re
import ssl
import sys
import urllib.error
import urllib.request
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")
SKIP_PREFIXES = (
    "http://127.0.0.1",
    "https://127.0.0.1",
    "http://localhost",
    "https://localhost",
)
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def strip_trailing_punct(url: str) -> str:
    # 平衡括号，同时剥离行尾标点
    while url and url[-1] in ".,;:!?。，；：！？`\"'":
        url = url[:-1]
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1]
    return url


def collect_urls() -> dict[str, list[str]]:
    url_sources: dict[str, set[str]] = defaultdict(set)
    targets = list(sorted((ROOT / "docs").rglob("*.md")))
    readme = ROOT / "README.md"
    if readme.exists():
        targets.append(readme)

    for path in targets:
        rel = str(path.relative_to(ROOT))
        in_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for match in URL_RE.finditer(line):
                url = strip_trailing_punct(match.group(0))
                if not url or url.startswith(SKIP_PREFIXES):
                    continue
                url_sources[url].add(rel)

    return {u: sorted(srcs) for u, srcs in sorted(url_sources.items())}


def check_one(url: str, timeout: int = 12) -> tuple[str, str, str]:
    """返回 (url, category, detail)，category 为 ok / warn / broken。"""
    ctx = ssl.create_default_context()
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }

    last_err = ""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                code = getattr(resp, "status", 200)
                if 200 <= code < 400:
                    return (url, "ok", f"HTTP {code}")
                if code in (401, 403, 405, 429):
                    if method == "HEAD":
                        continue
                    return (url, "warn", f"HTTP {code}（反爬/限流，建议人工确认）")
                return (url, "broken", f"HTTP {code}")
        except urllib.error.HTTPError as e:
            code = e.code
            last_err = f"HTTP {code}"
            if code in (401, 403, 405, 406, 429):
                if method == "HEAD":
                    continue
                return (url, "warn", f"HTTP {code}（反爬/限流，建议人工确认）")
            if code == 404 or code == 410 or code >= 500:
                if method == "HEAD":
                    continue
                return (url, "broken", f"HTTP {code}")
            if method == "HEAD":
                continue
            return (url, "warn", f"HTTP {code}")
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            if method == "HEAD":
                continue
            return (url, "broken", last_err)

    return (url, "broken", last_err or "Unknown error")


def main() -> int:
    parser = argparse.ArgumentParser(description="巡检站内 Markdown 文档中的外部链接存活状态")
    parser.add_argument("--workers", type=int, default=16, help="并发线程数（默认 16）")
    parser.add_argument("--timeout", type=int, default=12, help="单次请求超时秒数（默认 12）")
    parser.add_argument("--summary", type=str, default="", help="输出 Markdown 汇总报告路径（如 $GITHUB_STEP_SUMMARY）")
    parser.add_argument("--fail-on-broken", action="store_true", help="存在明确失效外链（404/410/5xx/连接失败）时返回非零退出码")
    args = parser.parse_args()

    url_sources = collect_urls()
    ok_list, warn_list, broken_list = [], [], []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(check_one, url, args.timeout): url for url in url_sources}
        for fut in concurrent.futures.as_completed(futures):
            url, cat, detail = fut.result()
            entry = (url, detail, url_sources[url])
            if cat == "ok":
                ok_list.append(entry)
            elif cat == "warn":
                warn_list.append(entry)
            else:
                broken_list.append(entry)

    broken_list.sort(key=lambda x: x[0])
    warn_list.sort(key=lambda x: x[0])

    lines = [
        "## DS 自学指南 · 外部链接巡检报告",
        "",
        f"- 扫描唯一外部 URL 总数：**{len(url_sources)}**",
        f"- 正常可访问（2xx/3xx）：**{len(ok_list)}**",
        f"- 受反爬/限流保护（403/429 等，需人工抽查）：**{len(warn_list)}**",
        f"- 疑似失效（404/410/5xx/超时连接失败）：**{len(broken_list)}**",
        "",
    ]

    if broken_list:
        lines.extend(["### 疑似失效外链", "", "| URL | 状态 | 引用文档 |", "| :--- | :--- | :--- |"])
        for url, detail, srcs in broken_list:
            src_str = ", ".join(srcs[:3]) + (f" 等 {len(srcs)} 处" if len(srcs) > 3 else "")
            lines.append(f"| {url} | `{detail}` | `{src_str}` |")
        lines.append("")

    if warn_list:
        lines.extend(["### 受反爬或限流提示（非断链，供人工抽查）", "", "| URL | 状态 | 引用文档 |", "| :--- | :--- | :--- |"])
        for url, detail, srcs in warn_list:
            src_str = ", ".join(srcs[:3]) + (f" 等 {len(srcs)} 处" if len(srcs) > 3 else "")
            lines.append(f"| {url} | `{detail}` | `{src_str}` |")
        lines.append("")

    report = "\n".join(lines)
    print(report)

    if args.summary:
        pathlib.Path(args.summary).write_text(report + "\n", encoding="utf-8")

    if args.fail_on_broken and broken_list:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
