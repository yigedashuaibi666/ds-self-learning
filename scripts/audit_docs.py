#!/usr/bin/env python3
"""
DS 自学指南 · 文档自动化体检脚本 (audit_docs.py)

零第三方依赖，检查以下 5 类质量指标：
1. 站内相对链接有效性 & 无效尖括号相对路径（如 <../xxx.md>）& 0 站内链接统计
2. STYLE_GUIDE.md 定义的去 AI 味禁用词扫描
3. docs/培养方案与学科标准/ 中的内部调研草稿元叙述残留
4. 课程卡片成熟度状态统计与基础字段完整性
5. 未做成可点击链接的裸域名反引号 & 已知过时外链域名提示

用法:
  ./.venv/bin/python scripts/audit_docs.py           # 输出摘要体检报告
  ./.venv/bin/python scripts/audit_docs.py --detail  # 输出逐文件详细命中行号
  ./.venv/bin/python scripts/audit_docs.py --strict  # 发现断链/无效语法时返回非零退出码
"""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT, "docs")

BANNED_WORDS = [
    "脊梁",
    "总枢纽",
    "重装内核",
    "基因配装",
    "天花板",
    "殿堂级",
    "传奇神课",
    "传世神作",
    "降维打击",
    "任督二脉",
    "弗兰肯斯坦",
    "双螺旋",
    "黄金分水岭",
    "终极圣经",
    "封神",
    "破冰派",
    "厚底座派",
    "硬核流",
    "跨界流",
    "跨界应用流",
    "筑基期",
    "极具穿透力",
    "赋能",
    "深度剖析",
    "全景剖析",
    "值得注意的是",
    "需要指出的是",
    "总而言之",
    "综上所述",
    "不言而喻",
    "毋庸置疑",
]

META_DRAFT_PHRASES = [
    "调研报告",
    "深度调研",
    "借鉴建议",
    "直接复刻",
    "筹备《DS自学指南》",
    "编写个人《DS自学指南》",
    "课程架构师",
]

DEPRECATED_DOMAINS = [
    "stellar.mit.edu",
]

EXCLUDED_COURSE_FOLDERS = {
    "javascripts",
    "培养方案与学科标准",
    "必学工具",
}

INT_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#][^)]*)\)")
MERMAID_CLICK_RE = re.compile(r'^\s*click\s+\S+\s+"([^"]+)"')
ANGLE_REL_RE = re.compile(r"<([^>\s]+)>")
BACKTICK_DOMAIN_RE = re.compile(
    r"`([a-zA-Z0-9.-]+\.(?:edu|org|com|ai|nz|net|wiki)(?:/[^`]*)?)`"
)


def is_course_card(rel_path: str) -> bool:
    parts = rel_path.split(os.sep)
    if len(parts) < 2:
        return False
    if parts[0] in EXCLUDED_COURSE_FOLDERS:
        return False
    if parts[-1] == "index.md":
        return False
    return True


def audit(detail: bool = False) -> tuple[int, int]:
    md_files = sorted(glob.glob(os.path.join(DOCS_DIR, "**", "*.md"), recursive=True))

    broken_links: list[tuple[str, int, str]] = []
    bad_angle_links: list[tuple[str, int, str]] = []
    zero_int_link_files: list[str] = []

    banned_counter: Counter[str] = Counter()
    banned_hits: dict[str, list[tuple[int, str]]] = defaultdict(list)

    meta_hits: dict[str, list[tuple[int, str]]] = defaultdict(list)
    unlinked_domains: dict[str, list[str]] = defaultdict(list)
    deprecated_hits: list[tuple[str, int, str]] = []

    maturity_counts: Counter[str] = Counter()
    missing_offering_field: list[str] = []
    unlinked_prereq_courses: list[str] = []

    for filepath in md_files:
        rel = os.path.relpath(filepath, DOCS_DIR)
        with open(filepath, encoding="utf-8") as fh:
            text = fh.read()
        lines = text.splitlines()

        internal_link_count = 0
        in_code_block = False
        in_mermaid_block = False

        for idx, line in enumerate(lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```"):
                if not in_code_block:
                    in_code_block = True
                    in_mermaid_block = stripped.startswith("```mermaid")
                else:
                    in_code_block = False
                    in_mermaid_block = False
                continue
            if in_code_block:
                if in_mermaid_block:
                    mc = MERMAID_CLICK_RE.match(line)
                    if mc:
                        target = mc.group(1).strip()
                        if target and not target.startswith(("http://", "https://", "#")):
                            # In MkDocs directory URLs, page foo/bar.md renders at foo/bar/index.html,
                            # so relative click URLs resolve against docs/<rel_without_ext>/ (except index.md).
                            base_dir = (
                                os.path.dirname(filepath)
                                if os.path.basename(filepath) == "index.md"
                                else os.path.splitext(filepath)[0]
                            )
                            clean = target.split("#", 1)[0].rstrip("/")
                            resolved_md = os.path.normpath(os.path.join(base_dir, clean + ".md"))
                            resolved_idx = os.path.normpath(os.path.join(base_dir, clean, "index.md"))
                            if not (os.path.exists(resolved_md) or os.path.exists(resolved_idx)):
                                broken_links.append((rel, idx, f"mermaid click -> {target}"))
                continue

            # 1. Internal links validation
            for match in INT_LINK_RE.finditer(line):
                raw_target = match.group(1).strip()
                if raw_target.startswith(("http://", "https://", "mailto:")):
                    continue
                internal_link_count += 1
                target_path = raw_target.split("#", 1)[0]
                if not target_path:
                    continue
                resolved = os.path.normpath(
                    os.path.join(os.path.dirname(filepath), target_path)
                )
                if not os.path.exists(resolved):
                    broken_links.append((rel, idx, raw_target))

            # 2. Invalid <relative/path.md> autolinks
            for match in ANGLE_REL_RE.finditer(line):
                val = match.group(1)
                if (
                    not val.startswith(("http://", "https://", "mailto:", "/"))
                    and not val.lower().startswith(("br", "sub", "sup", "a", "img", "span", "div"))
                    and ("/" in val or val.endswith(".md"))
                ):
                    bad_angle_links.append((rel, idx, f"<{val}>"))

            # 3. Banned AI-slop words
            for word in BANNED_WORDS:
                if word in line:
                    count = line.count(word)
                    banned_counter[word] += count
                    banned_hits[rel].append((idx, word))

            # 4. Meta-draft phrases inside curriculum directory
            if rel.startswith("培养方案与学科标准" + os.sep):
                for phrase in META_DRAFT_PHRASES:
                    if phrase in line:
                        meta_hits[rel].append((idx, phrase))

            # 5. Unlinked backticked domains
            for match in BACKTICK_DOMAIN_RE.finditer(line):
                unlinked_domains[rel].append(match.group(1))

            # 6. Deprecated domains
            for dom in DEPRECATED_DOMAINS:
                if dom in line:
                    deprecated_hits.append((rel, idx, dom))

        if internal_link_count == 0:
            zero_int_link_files.append(rel)

        # 7. Course card status & field checks
        if is_course_card(rel):
            if "🟢" in text:
                maturity_counts["🟢 作者亲测精修"] += 1
            elif "🟡" in text:
                maturity_counts["🟡 社区口碑校验"] += 1
            elif "⚪" in text:
                maturity_counts["⚪ 索引卡片"] += 1
            elif "初版卡片 · 持续迭代中" in text:
                maturity_counts["(旧版未标注占位页)"] += 1
            else:
                maturity_counts["(未标注状态)"] += 1

            if "推荐自学学期" not in text and "推荐归档学期" not in text:
                missing_offering_field.append(rel)

            prereq_lines = [l for l in lines if "先修要求" in l]
            if prereq_lines:
                p_line = prereq_lines[0]
                if "无（" not in p_line and "无(" not in p_line and "](" not in p_line:
                    unlinked_prereq_courses.append(rel)

    # --- Print report ---
    print("=" * 68)
    print(f"DS 自学指南 · 文档体检报告 (共扫描 {len(md_files)} 篇 docs/*.md)")
    print("=" * 68)

    print("\n[1] 硬性链接与语法检查")
    print(f"  - 失效站内链接      : {len(broken_links)}")
    for rel, ln, target in broken_links:
        print(f"      ERROR {rel}:{ln} -> {target}")
    print(f"  - 无效尖括号路径    : {len(bad_angle_links)}")
    for rel, ln, val in bad_angle_links:
        print(f"      ERROR {rel}:{ln} -> {val}")
    print(f"  - 零站内链接文档数  : {len(zero_int_link_files)} / {len(md_files)}")

    print("\n[2] 去 AI 味禁用词扫描")
    total_banned = sum(banned_counter.values())
    print(f"  - 总命中次数        : {total_banned}（涉及 {len(banned_hits)} 篇文档）")
    if banned_counter:
        top_items = ", ".join(f"{w}({c})" for w, c in banned_counter.most_common(10))
        print(f"  - 高频 Top 10       : {top_items}")
    if detail and banned_hits:
        for rel, entries in sorted(banned_hits.items()):
            summary = ", ".join(f"L{ln}:{w}" for ln, w in entries[:8])
            more = f" ... (+{len(entries)-8})" if len(entries) > 8 else ""
            print(f"      {rel}: {summary}{more}")

    print("\n[3] 培养方案专栏 · 内部草稿元叙述残留")
    print(f"  - 命中文档数        : {len(meta_hits)} 篇")
    if detail and meta_hits:
        for rel, entries in sorted(meta_hits.items()):
            phrases = sorted({p for _, p in entries})
            print(f"      {rel}: {', '.join(phrases)}")

    print("\n[4] 核心课程卡片成熟度与字段检查")
    total_courses = sum(maturity_counts.values())
    print(f"  - 课程卡片总数      : {total_courses}")
    for k, v in maturity_counts.most_common():
        print(f"      {k:<18}: {v}")
    print(f"  - 缺「推荐自学学期」: {len(missing_offering_field)} / {total_courses}")
    print(f"  - 先修要求未加内链  : {len(unlinked_prereq_courses)} / {total_courses}")

    print("\n[5] 外链形态提示")
    print(f"  - 含裸反引号域名文档: {len(unlinked_domains)} 篇")
    print(f"  - 已知过时域名命中  : {len(deprecated_hits)} 处")
    for rel, ln, dom in deprecated_hits:
        print(f"      WARN  {rel}:{ln} -> {dom}")
    if detail and unlinked_domains:
        for rel, doms in sorted(unlinked_domains.items()):
            print(f"      {rel}: {', '.join(sorted(set(doms)))}")

    print("\n" + "=" * 68)
    hard_errors = len(broken_links) + len(bad_angle_links)
    soft_warnings = total_banned + len(meta_hits) + len(deprecated_hits)
    print(f"汇总：硬错误 {hard_errors} 项 | 内容待优化项（禁用词/草稿残留/过时域）{soft_warnings} 项")
    print("=" * 68)
    return hard_errors, soft_warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="DS 自学指南文档自动化体检脚本")
    parser.add_argument("--detail", action="store_true", help="展示逐文件明细")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="若存在硬错误（断链或无效尖括号路径），返回非零退出码",
    )
    args = parser.parse_args()

    hard_errors, _ = audit(detail=args.detail)
    if args.strict and hard_errors > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
