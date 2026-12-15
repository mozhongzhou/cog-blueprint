#!/usr/bin/env python3
"""privacy_scan.py — cog-blueprint 隐私发布门禁（公开版）。

用法：
    python scripts/privacy_scan.py [目标目录] [--wordlist 词表路径] [--git]

两层设计：
    1. 通用模式（本文件内置，公开）：路径形态、令牌前缀、邮箱手机号等。
    2. 真值词表（私有，不入库）：真实姓名、昵称、域名、内部编号等。
       用 --wordlist 指定，或设环境变量 COG_PRIVACY_WORDLIST。

扫描面：文本文件正文（跳过二进制资产）；--git 时加扫提交的 author / email / 提交信息。
命中即退出码 1。只报文件、行号与命中类型，不回显凭据原值。
"""
import argparse
import os
import re
import subprocess
import sys

GENERIC_PATTERNS = [
    ("win-abs-path", re.compile(r"[A-Za-z]:\\(?!path\\to\b)")),
    ("unix-user-path", re.compile(r"/(?:home|Users)/[A-Za-z0-9_.-]+")),
    ("appdata-path", re.compile(r"AppData[/\\]")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("cn-mobile", re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")),
    ("token-aws", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("token-openai", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}")),
    ("token-github", re.compile(r"\bgh[po]_[A-Za-z0-9]{20,}")),
    ("token-bearer", re.compile(r"Bearer\s+[A-Za-z0-9._-]{16,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".archify"}

# 扫描前规范化：屏蔽 base64 资源（字体/图标），还原 JSON 转义（\n、\uXXXX），
# 避免在图表 HTML 内嵌数据里误报（如 base64 字符巧合、":\n" 被当成盘符路径）。
_BASE64_RE = re.compile(r"data:[A-Za-z0-9.+/-]+;base64,[A-Za-z0-9+/=]+")
_UNICODE_RE = re.compile(r"\\u([0-9a-fA-F]{4})")


def normalize_line(line):
    line = _BASE64_RE.sub("data:base64", line)
    line = _UNICODE_RE.sub(lambda m: chr(int(m.group(1), 16)), line)
    line = line.replace("\\n", " ").replace("\\t", " ").replace("\\r", " ")
    return line


def load_wordlist(path):
    if not path or not os.path.exists(path):
        return []
    terms = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                terms.append(line)
    return terms


def scan_text(text, terms):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        line = normalize_line(line)
        for name, pat in GENERIC_PATTERNS:
            if pat.search(line):
                hits.append((i, name, line.strip()[:60]))
        low = line.lower()
        for t in terms:
            if t.lower() in low:
                hits.append((i, f"wordlist:{t}", line.strip()[:60]))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="?", default=".")
    ap.add_argument("--wordlist", default=os.environ.get("COG_PRIVACY_WORDLIST"))
    ap.add_argument("--git", action="store_true", help="同时扫描提交的 author/email/提交信息")
    args = ap.parse_args()

    terms = load_wordlist(args.wordlist)
    print(f"通用模式 {len(GENERIC_PATTERNS)} 条；真值词表 {len(terms)} 条"
          + ("" if terms else "（未提供词表，建议用 --wordlist 指向私有词表）"))

    total = 0
    for root, dirs, files in os.walk(args.target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            p = os.path.join(root, fn)
            try:
                raw = open(p, "rb").read()
            except OSError:
                continue
            if b"\x00" in raw[:8192]:
                continue  # 二进制资产（图片/字体等）不做文本扫描
            text = raw.decode("utf-8", errors="replace")
            hits = scan_text(text, terms)
            for ln, kind, ctx in hits:
                print(f"{os.path.relpath(p, args.target)}:{ln}: [{kind}] {ctx}")
            total += len(hits)

    if args.git:
        r = subprocess.run("git log --format=%an|%ae|%ce|%s", shell=True,
                           cwd=args.target, capture_output=True, text=True)
        for ln, kind, ctx in scan_text(r.stdout, terms):
            print(f"git-meta:{ln}: [{kind}] {ctx}")
            total += 1

    print(f"\n命中总数：{total}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
