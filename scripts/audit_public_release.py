"""Automated pre-release sanitization, copyright, path, and broken-link auditor."""
import argparse
import re
import sys
from pathlib import Path

SENSITIVE_PATTERNS = {
    "SECRET_OR_KEY": re.compile(
        r"(sk-(?:proj-|live-|test-)?[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY)"
    ),
    "LOCAL_ABS_PATH": re.compile(
        r"(?i)([A-Z]:\\(?:Users|AI_Skills|Project|Research_Cache|AI_Runtime)\\|[A-Z]:/(?:Users|AI_Skills|Project|Research_Cache|AI_Runtime)/|127\.0\.0\.1:7890)"
    ),
    "PROMO_OR_PII": re.compile(r"(xhslink\.|小红书讲解|小红书视频|wxid_[A-Za-z0-9_-]+|加微信)"),
}
FORBIDDEN_FILENAMES = {".env", ".source.json", "handoff.current.md", "important-paths.current.json", "PROGRESS.md"}
FORBIDDEN_EXTS = {".pdf", ".docx", ".pptx", ".sqlite", ".sqlite3", ".pem", ".key"}
TEXT_EXTS = {
    ".md", ".py", ".ts", ".tsx", ".js", ".jsx", ".json", ".yaml", ".yml",
    ".toml", ".ps1", ".sh", ".txt", ".csv", ".html", ".svg", ".example",
}

LINK_RE = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)|<img[^>]+src=["\']([^"\']+)["\']')


def audit_repo(repo_root: Path, extra_deny: re.Pattern | None = None) -> list[str]:
    findings = []
    for p in repo_root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(repo_root).as_posix()
        if any(part in {".git", "node_modules", ".venv", "__pycache__"} for part in p.parts):
            continue
        if p.name in FORBIDDEN_FILENAMES:
            findings.append(f"[FORBIDDEN_FILE] {rel}")
        if p.suffix.lower() in FORBIDDEN_EXTS:
            findings.append(f"[FORBIDDEN_EXT] {rel}")
        if p.suffix.lower() in TEXT_EXTS or p.name == "Dockerfile":
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            is_self = p.name == "audit_public_release.py"
            for idx, line in enumerate(text.splitlines(), 1):
                if not is_self:
                    for cat, pat in SENSITIVE_PATTERNS.items():
                        if pat.search(line):
                            if "tests/" in rel and ("STAGE_A_WINDOWS" in line or "nosec" in line):
                                continue
                            findings.append(f"[{cat}] {rel}:L{idx} -> {line.strip()[:100]}")
                if extra_deny and extra_deny.search(line):
                    findings.append(f"[CUSTOM_DENY] {rel}:L{idx} -> {line.strip()[:100]}")
            if p.suffix.lower() == ".md":
                # Strip fenced code blocks and inline code spans before validating links
                clean_md = re.sub(r"```.*?```", "", text, flags=re.S)
                clean_md = re.sub(r"`[^`\n]+`", "", clean_md)
                for m in LINK_RE.finditer(clean_md):
                    target = (m.group(1) or m.group(2) or "").strip()
                    if not target or target.startswith(("http://", "https://", "mailto:", "#", "rs://")):
                        continue
                    target_path = target.split("#")[0].split("?")[0]
                    if not target_path:
                        continue
                    resolved = (p.parent / target_path).resolve()
                    if not resolved.exists():
                        findings.append(f"[BROKEN_LINK] {rel} -> {target}")
    return findings


def main():
    parser = argparse.ArgumentParser(description="Pre-release public repository sanitization & link auditor.")
    parser.add_argument("paths", nargs="*", default=["."], help="Repository directories to audit")
    parser.add_argument("--deny-regex", default="", help="Optional private regex passed at runtime (never stored in repo)")
    args = parser.parse_args()

    extra_deny = re.compile(args.deny_regex) if args.deny_regex else None
    total_issues = 0
    for raw in args.paths:
        root = Path(raw)
        issues = audit_repo(root, extra_deny=extra_deny)
        status = "PASS (0 issues)" if not issues else f"FAIL ({len(issues)} issues)"
        print(f"=== AUDIT: {root.name} -> {status} ===")
        for item in issues[:30]:
            print("  ", item)
        if len(issues) > 30:
            print(f"   ... (+{len(issues) - 30} more)")
        total_issues += len(issues)
    sys.exit(1 if total_issues else 0)


if __name__ == "__main__":
    main()
