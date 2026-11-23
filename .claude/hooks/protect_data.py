#!/usr/bin/env python3
"""PreToolUse(Bash) hook：拦截会删除、移动或清空受保护数据的命令。

受保护：subs/、txt/、summaries/、seen.txt（见 AGENTS.md "数据保护"）。
只拦破坏性操作，写入新文件、追加 seen.txt（>>）不受影响。
命中时 exit 2，stderr 的原因会反馈给 Agent；确需删除请先向用户确认，由用户手动执行。
"""
import json, re, sys

PROTECTED = re.compile(r"(?:^|[\s'\"/=(])(?:\./)?(?:subs|txt|summaries)(?:/|$|[\s'\";)&|])|seen\.txt")

RULES = [
    # 删除/移动/截断类命令 + 出现受保护路径（含 cd subs && rm * 这类写法）
    (re.compile(r"(?:^|[\s;&|(`])(?:sudo\s+)?(?:rm|rmdir|unlink|shred|truncate|mv)\b"), "删除/移动"),
    (re.compile(r"\bfind\b.*(?:-delete|-exec\s+(?:rm|mv|unlink)\b)"), "find 删除"),
    (re.compile(r"\bgit\s+rm\b"), "git rm"),
    (re.compile(r"\b(?:rmtree|os\.remove|os\.unlink|\.unlink\(|send2trash)"), "脚本删除"),
]
# 用单个 > 覆盖 seen.txt 会清空已读记录（>> 追加允许）
TRUNCATE_SEEN = re.compile(r"(?<!>)>\s*(?:\S*/)?seen\.txt\b")
# 在项目根目录直接 rm 通配符或当前目录
RM_EVERYTHING = re.compile(r"(?:^|[\s;&|])rm\s+(?:-\S+\s+)*(?:\*|\.|\./|\./\*)(?:\s|$)")
# 不带路径也会丢弃未提交的新总结/字幕的 git 操作
GIT_DISCARD = re.compile(r"\bgit\s+(?:clean\b|reset\s+(?:\S+\s+)*--hard\b|(?:checkout|restore)\s+(?:--\s+)?\.(?:\s|$))")


def check(cmd: str):
    if TRUNCATE_SEEN.search(cmd):
        return "用 > 覆盖 seen.txt 会清空已读记录（追加请用 >>）"
    if RM_EVERYTHING.search(cmd):
        return "rm 通配符/当前目录可能删除整个工作区数据"
    if GIT_DISCARD.search(cmd):
        return "该 git 操作会丢弃未提交的总结/字幕/文字稿"
    if PROTECTED.search(cmd):
        for pat, label in RULES:
            if pat.search(cmd):
                return f"{label}命令涉及受保护数据（subs/ txt/ summaries/ seen.txt）"
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    cmd = (data.get("tool_input") or {}).get("command") or ""
    reason = check(cmd)
    if reason:
        print(f"已被 videoResearch 数据保护 hook 拦截：{reason}。"
              "这些数据禁止删除/移动/清空（见 AGENTS.md）；确需操作请停下来向用户说明并由用户手动执行。",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
