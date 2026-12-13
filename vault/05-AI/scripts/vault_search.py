#!/usr/bin/env python3
"""
Fast, low-token keyword retrieval tool for the Obsidian vault.
Resolves the vault root relative to this script so it works from any CWD.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parents[2]
INDEX_CACHE_PATH = Path(__file__).resolve().parent / ".vault_index.json"
MASTER_INDEX_PATH = VAULT_ROOT / "00-Start-Here" / "Index.md"

CATEGORY_MAP: dict[str, str] = {
    "start": "00-Start-Here",
    "design": "01-Game-Design",
    "content": "02-Content",
    "plants": "02-Content/Plants",
    "fertilizers": "02-Content/Fertilizers",
    "slingshots": "02-Content/Slingshots",
    "zones": "02-Content/Zones",
    "traits": "02-Content/Traits",
    "mutations": "02-Content/Mutations",
    "sizes": "02-Content/Sizes",
    "weather": "02-Content/Weather",
    "ui": "03-UI",
    "assets": "04-Assets",
    "ai": "05-AI",
    "skills": "05-AI/skills",
}

HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+(.+)$")
TAG_RE = re.compile(r"(?<!\S)#([A-Za-z0-9_/-]+)")
WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
MDLINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def iter_vault_files(extensions: tuple[str, ...] | None = None) -> list[Path]:
    files: list[Path] = []
    for path in sorted(VAULT_ROOT.rglob("*")):
        rel_parts = path.relative_to(VAULT_ROOT).parts
        if any(part.startswith(".") for part in rel_parts):
            continue
        if not path.is_file():
            continue
        if extensions is None or path.suffix.lower() in extensions:
            files.append(path)
    return files


def categorize(rel_path: str) -> str:
    parts = Path(rel_path).parts
    if len(parts) >= 2 and parts[0] == "02-Content":
        return parts[1].lower()
    if len(parts) >= 2 and parts[0] == "05-AI" and parts[1] == "skills":
        return "skills"
    if parts:
        first = parts[0]
        for alias, prefix in CATEGORY_MAP.items():
            if prefix == first:
                return alias
    return "root"


def build_index() -> dict:
    entries = []
    for path in iter_vault_files(extensions=(".md",)):
        rel = path.relative_to(VAULT_ROOT).as_posix()
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        lines = text.splitlines()
        headings: list[str] = []
        tags: set[str] = set()
        for line in lines:
            hm = HEADING_RE.match(line)
            if hm:
                headings.append(hm.group(1).strip())
            for tm in TAG_RE.findall(line):
                tags.add(tm.lower())
        entries.append(
            {
                "path": rel,
                "stem": path.stem,
                "category": categorize(rel),
                "mtime": path.stat().st_mtime,
                "headings": headings,
                "tags": sorted(tags),
                "lines": lines,
            }
        )
    data = {"version": 1, "entries": entries}
    INDEX_CACHE_PATH.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    return data


def load_index(force_rebuild: bool = False) -> dict:
    if force_rebuild or not INDEX_CACHE_PATH.exists():
        return build_index()
    try:
        data = json.loads(INDEX_CACHE_PATH.read_text(encoding="utf-8"))
        entries = data.get("entries", [])
    except (OSError, json.JSONDecodeError):
        return build_index()

    current_files = iter_vault_files(extensions=(".md",))
    if len(current_files) != len(entries):
        return build_index()

    cached_mtimes = {e["path"]: e["mtime"] for e in entries}
    for path in current_files:
        rel = path.relative_to(VAULT_ROOT).as_posix()
        if cached_mtimes.get(rel) != path.stat().st_mtime:
            return build_index()
    return data


def tokenize_keywords(raw_args: list[str]) -> tuple[list[str], list[str]]:
    phrases: list[str] = []
    tokens: list[str] = []
    seen: set[str] = set()
    for arg in raw_args:
        cleaned = arg.strip().lower()
        if not cleaned:
            continue
        if " " in cleaned:
            phrases.append(cleaned)
        for tok in re.split(r"[\s,]+", cleaned):
            if tok and tok not in seen:
                seen.add(tok)
                tokens.append(tok)
    return tokens, phrases


def score_entry(entry: dict, tokens: list[str], phrases: list[str]) -> tuple[int, list[tuple[int, str]]]:
    stem_l = entry["stem"].lower()
    path_l = entry["path"].lower()
    headings_l = [h.lower() for h in entry["headings"]]
    tags_set = set(entry["tags"])
    lines: list[str] = entry["lines"]

    score = 0
    matched_tokens: set[str] = set()
    snippet_hits: list[tuple[int, int, str]] = []  # (priority, line_no, text)

    for tok in tokens:
        tok_matched = False
        if stem_l == tok:
            score += 25
            tok_matched = True
        elif tok in stem_l:
            score += 12
            tok_matched = True

        if tok in path_l:
            score += 6
            tok_matched = True

        if tok in tags_set:
            score += 5
            tok_matched = True

        for h in headings_l:
            if tok in h:
                score += 5
                tok_matched = True
                break

        body_hits = 0
        for idx, line in enumerate(lines, start=1):
            if tok in line.lower():
                tok_matched = True
                if body_hits < 6:
                    score += 1
                    body_hits += 1
                is_heading = bool(HEADING_RE.match(line))
                snippet_hits.append((0 if is_heading else 1, idx, line.strip()))

        if tok_matched:
            matched_tokens.add(tok)

    if len(tokens) > 1:
        score += 8 * len(matched_tokens)

    for phrase in phrases:
        if phrase in stem_l:
            score += 20
        for idx, line in enumerate(lines, start=1):
            if phrase in line.lower():
                score += 6
                snippet_hits.append((0, idx, line.strip()))
                break

    # Deduplicate and rank snippets by priority then line number
    seen_lines: set[int] = set()
    ordered_snippets: list[tuple[int, str]] = []
    for _, line_no, text in sorted(snippet_hits, key=lambda item: (item[0], item[1])):
        if line_no in seen_lines or not text:
            continue
        seen_lines.add(line_no)
        if len(text) > 160:
            text = text[:157] + "..."
        ordered_snippets.append((line_no, text))

    return score, ordered_snippets


def check_index_coverage() -> int:
    if not MASTER_INDEX_PATH.exists():
        print(f"ERROR: Missing master index at {MASTER_INDEX_PATH}", file=sys.stderr)
        return 2

    index_text = MASTER_INDEX_PATH.read_text(encoding="utf-8", errors="replace")
    all_files = iter_vault_files()
    rel_set = {p.relative_to(VAULT_ROOT).as_posix() for p in all_files}
    stem_map: dict[str, list[str]] = {}
    for rel in rel_set:
        stem = Path(rel).stem
        stem_map.setdefault(stem, []).append(rel)

    linked_paths: set[str] = set()
    broken_links: list[str] = []

    for target in WIKILINK_RE.findall(index_text):
        norm = target.strip()
        if norm in rel_set:
            linked_paths.add(norm)
        elif f"{norm}.md" in rel_set:
            linked_paths.add(f"{norm}.md")
        elif norm in stem_map:
            linked_paths.update(stem_map[norm])
        else:
            broken_links.append(f"[[{norm}]]")

    for target in MDLINK_RE.findall(index_text):
        norm = target.strip().lstrip("./")
        if norm.startswith(("http://", "https://", "#")):
            continue
        if norm in rel_set:
            linked_paths.add(norm)
        else:
            broken_links.append(f"({target})")

    ignored_self = {"00-Start-Here/Index.md"}
    unlinked = sorted(rel_set - linked_paths - ignored_self)

    print(f"Vault files: {len(rel_set)} | Linked in Index.md: {len(linked_paths)}")
    if broken_links:
        print(f"Broken links ({len(broken_links)}):")
        for b in broken_links:
            print(f"  - {b}")
    if unlinked:
        print(f"Unlinked files ({len(unlinked)}):")
        for u in unlinked:
            print(f"  - {u}")
    if not broken_links and not unlinked:
        print("Index check PASSED: 0 broken links, 0 unlinked files.")
        return 0
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keyword-based vault search to retrieve only relevant notes/snippets."
    )
    parser.add_argument("keywords", nargs="*", help="Keywords or quoted phrases to search.")
    parser.add_argument(
        "-c",
        "--category",
        choices=sorted(CATEGORY_MAP.keys()),
        help="Restrict search to a specific vault category/folder.",
    )
    parser.add_argument("-k", "--limit", type=int, default=6, help="Max results (default: 6).")
    parser.add_argument(
        "-s",
        "--snippets",
        type=int,
        default=2,
        help="Max matching snippet lines per file (default: 2).",
    )
    parser.add_argument(
        "--paths-only",
        action="store_true",
        help="Output only ranked file paths and scores.",
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Force rebuild of .vault_index.json.",
    )
    parser.add_argument(
        "--check-index",
        action="store_true",
        help="Verify that 00-Start-Here/Index.md links every non-hidden file in the vault.",
    )
    args = parser.parse_args()

    data = load_index(force_rebuild=args.reindex)

    if args.check_index:
        return check_index_coverage()

    if not args.keywords:
        parser.print_help()
        return 0

    tokens, phrases = tokenize_keywords(args.keywords)
    if not tokens:
        print("No valid keywords provided.", file=sys.stderr)
        return 1

    prefix_filter = CATEGORY_MAP[args.category] if args.category else None
    results = []
    for entry in data["entries"]:
        if prefix_filter and not entry["path"].startswith(prefix_filter):
            continue
        score, snippets = score_entry(entry, tokens, phrases)
        if score > 0:
            results.append((score, entry["path"], snippets))

    results.sort(key=lambda item: (-item[0], item[1]))
    top = results[: max(1, args.limit)]

    if not top:
        print("No matches found.")
        return 0

    for score, path, snippets in top:
        print(f"[{score}] {path}")
        if not args.paths_only and args.snippets > 0:
            for line_no, text in snippets[: args.snippets]:
                print(f"  L{line_no}: {text}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
