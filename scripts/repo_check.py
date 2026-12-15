#!/usr/bin/env python3
"""repo_check.py — cog-blueprint 仓库结构门禁。

用法：
    python scripts/repo_check.py [仓库根]

检查五项：
    1. 关键文件在位（README / AGENT / LICENSE / CONTRIBUTING，docs 00–10）
    2. Markdown 相对链接与图片目标存在
    3. 每张 diagram/*.html 都有 diagram/preview/*.png 预览图
    4. skills/**/SKILL.md 的 frontmatter 含 name 与 description（Use when 句式）
    5. templates/ 与 examples/ 下的 JSON 可解析
命中即退出码 1。
"""
import json
import os
import re
import sys

SKIP_DIRS = {".git", ".archify", "node_modules", "__pycache__", ".venv", "venv"}


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    meta = {}
    for line in text[3:end].strip("\n").splitlines():
        m = re.match(r"([A-Za-z_][A-Za-z0-9_]*):\s*(.*)", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return meta


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    failures = []

    def fail(msg):
        failures.append(msg)

    for rel in ("README.md", "README.zh.md", "AGENT.md", "AGENT.zh.md",
                "CONTRIBUTING.md", "CONTRIBUTING.zh.md", "LICENSE"):
        if not os.path.exists(os.path.join(root, rel)):
            fail(f"缺少关键文件：{rel}")

    docs_dir = os.path.join(root, "docs")
    docs = sorted(
        d for d in os.listdir(docs_dir) if re.match(r"\d\d-.*\.md$", d)
    ) if os.path.isdir(docs_dir) else []
    for i in range(0, 11):
        prefix = f"{i:02d}-"
        matches = [d for d in docs if d.startswith(prefix)]
        if not matches:
            fail(f"docs/ 缺少 {prefix}*.md")
        for d in matches:
            if not os.path.exists(os.path.join(docs_dir, "zh", d)):
                fail(f"缺少中文版：docs/zh/{d}")

    md_files, json_files = [], []
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            p = os.path.join(base, fn)
            rel = os.path.relpath(p, root).replace("\\", "/")
            if fn.endswith(".md"):
                md_files.append(p)
            if fn.endswith(".json") and rel.startswith(("templates/", "examples/")):
                json_files.append(p)

    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for p in md_files:
        text = open(p, encoding="utf-8", errors="replace").read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in link_re.finditer(text):
            target = m.group(1).strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), target))
            if not os.path.exists(resolved):
                fail(f"断链：{os.path.relpath(p, root)} -> {target}")

    diagram_dir = os.path.join(root, "diagram")
    html_names = []
    if os.path.isdir(diagram_dir):
        for fn in sorted(os.listdir(diagram_dir)):
            if fn.endswith(".html"):
                html_names.append(fn[:-5])
                png = os.path.join(diagram_dir, "preview", fn[:-5] + ".png")
                if not os.path.exists(png):
                    fail(f"缺少预览图：diagram/preview/{fn[:-5]}.png")
        preview_dir = os.path.join(diagram_dir, "preview")
        if os.path.isdir(preview_dir):
            for fn in sorted(os.listdir(preview_dir)):
                if fn.endswith(".png") and fn[:-4] not in html_names:
                    fail(f"预览图没有对应 HTML：diagram/preview/{fn}")
    else:
        fail("缺少 diagram/ 目录")

    skills_dir = os.path.join(root, "skills")
    skill_count = 0
    if os.path.isdir(skills_dir):
        for base, dirs, files in os.walk(skills_dir):
            if "SKILL.md" in files:
                skill_count += 1
                p = os.path.join(base, "SKILL.md")
                meta = parse_frontmatter(open(p, encoding="utf-8").read())
                if not meta or "name" not in meta or "description" not in meta:
                    fail(f"skill frontmatter 缺 name/description：{os.path.relpath(p, root)}")
                elif "Use when" not in meta.get("description", ""):
                    fail(f"skill description 未用 'Use when' 句式：{os.path.relpath(p, root)}")
                if not os.path.exists(os.path.join(base, "SKILL.zh.md")):
                    fail(f"缺少中文版：{os.path.relpath(os.path.join(base, 'SKILL.zh.md'), root)}")
        if skill_count == 0:
            fail("skills/ 下没有 SKILL.md")
    else:
        fail("缺少 skills/ 目录")

    tpl_dir = os.path.join(root, "templates")
    if os.path.isdir(tpl_dir):
        for fn in sorted(os.listdir(tpl_dir)):
            if fn.endswith(".md") and not os.path.exists(os.path.join(tpl_dir, "zh", fn)):
                fail(f"缺少中文版：templates/zh/{fn}")
        cfg_dir = os.path.join(tpl_dir, "config")
        if os.path.isdir(cfg_dir):
            for fn in sorted(os.listdir(cfg_dir)):
                if os.path.isfile(os.path.join(cfg_dir, fn)) and not os.path.exists(os.path.join(cfg_dir, "zh", fn)):
                    fail(f"缺少中文版：templates/config/zh/{fn}")

    for ex in ("real-cog", "zhibi"):
        if not os.path.exists(os.path.join(root, "examples", ex, "README.zh.md")):
            fail(f"缺少中文版：examples/{ex}/README.zh.md")

    for p in json_files:
        try:
            json.load(open(p, encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            fail(f"JSON 解析失败：{os.path.relpath(p, root)}（{e}）")

    print(f"检查：{len(md_files)} 篇 Markdown，{len(json_files)} 个 JSON，{len(html_names)} 张图，{skill_count} 个 skill")
    if failures:
        print(f"\n失败 {len(failures)} 项：")
        for f in failures:
            print(" -", f)
        sys.exit(1)
    print("通过：关键文件、文档链接、图件预览、skill 头、JSON 解析")


if __name__ == "__main__":
    main()
