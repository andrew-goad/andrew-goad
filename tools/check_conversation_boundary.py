#!/usr/bin/env python3
"""Reject named working-conversation collections from a proposed public tree.

This is an exact collection/link guard, not a semantic disclosure audit. Analytical
account histories, source-history datasets, narration transcripts and captions are
allowed. PDF annotations and archive interiors require their separate review.
"""
import argparse
import html
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from urllib.parse import unquote

COLLECTIONS = ("chat_history", "project_history")
TEXT_SUFFIXES = {".html", ".htm", ".md", ".txt", ".json", ".js", ".css", ".yml", ".yaml", ".csv", ".py", ".sql", ".rst", ".toml", ".xml"}
URL = re.compile(r'https?://[^\s<>\"\x27)]+|(?<=href=\")[^\"]+|(?<=href=\x27)[^\x27]+|(?<=\]\()[^)]+')
REFERENCE = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)', re.MULTILINE)


def decoded(value):
    value = html.unescape(str(value)).replace("\\/", "/").replace("\\", "/")
    for _ in range(3):
        changed = unquote(value).replace("\\", "/")
        if changed == value:
            break
        value = changed
    return value


def forbidden(value):
    parts = re.split(r"[/#?]", decoded(value).casefold())
    return any(part in COLLECTIONS for part in parts)


def targets(text):
    return [m.group(0) for m in URL.finditer(text)] + REFERENCE.findall(text)


def entries_from_root(root, artifact=False):
    root = Path(root).resolve()
    if artifact:
        for path in sorted(root.rglob("*")):
            if path.is_symlink():
                raise ValueError("Symlink in artifact: " + str(path.relative_to(root)))
            if path.is_file():
                yield path.relative_to(root).as_posix(), path
        return
    raw = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
    for name in raw.decode("utf-8").split("\0"):
        if not name:
            continue
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise ValueError("Tracked path is missing or not a regular file: " + name)
        yield name, path


def entries_from_map(path):
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = record if isinstance(record, list) else record["files"]
    seen = set()
    for row in rows:
        name = row["path"]
        p = PurePosixPath(name)
        if not name or p.is_absolute() or ".." in p.parts or "\\" in name or p.as_posix() != name or name.casefold() in seen:
            raise ValueError("Unsafe or duplicate virtual path: " + name)
        seen.add(name.casefold())
        source = Path(row["source"])
        if source.is_symlink() or not source.is_file():
            raise ValueError("Virtual source is missing or not a regular file: " + str(source))
        yield name, source


def inspect(entries):
    paths, links, files, texts = [], [], 0, 0
    for name, source in entries:
        files += 1
        if forbidden(name):
            paths.append(name)
            continue  # Do not read a disallowed collection body as text.
        if PurePosixPath(name).suffix.casefold() not in TEXT_SUFFIXES:
            continue
        try:
            content = source.read_text(encoding="utf-8-sig")
        except UnicodeError:
            continue
        texts += 1
        for target in sorted(set(targets(content))):
            if forbidden(target):
                links.append({"path": name, "target": target})
    return {"status": "PASS" if not paths and not links else "FAIL", "files": files,
            "text_files": texts, "prohibited_paths": paths, "prohibited_targets": links,
            "scope": "Exact Chat_History/project_history path segments and direct textual link targets; no generic history/transcript exclusion; no archive or PDF-annotation semantic claim."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--root", type=Path, default=Path("."))
    group.add_argument("--file-map", type=Path, help="Private validation only: JSON files[{path,source}] for a virtual tracked tree")
    parser.add_argument("--artifact", type=Path, help="Also inspect the fully assembled publication tree")
    parser.add_argument("--report", type=Path, help="Write evidence outside the public tree")
    args = parser.parse_args()
    results = {"repository": inspect(entries_from_map(args.file_map) if args.file_map else entries_from_root(args.root))}
    if args.artifact:
        results["artifact"] = inspect(entries_from_root(args.artifact, True))
    results["status"] = "PASS" if all(r["status"] == "PASS" for r in results.values()) else "FAIL"
    result = json.dumps(results, indent=2) + "\n"
    if args.report:
        args.report.write_text(result, encoding="utf-8")
    print(result, end="")
    return 0 if results["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
