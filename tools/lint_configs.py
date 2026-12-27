#!/usr/bin/env python3
"""
Automated CI Linter for minecraft-smp-guide-vn:
1. Validates all .json and .mcmeta files for strict JSON syntax.
2. Validates all .yml / .yaml files (via PyYAML if installed, plus indentation/tab checks).
3. Validates all .sk (Skript) example files for 4-space indentation, zero tabs, and balanced quotes.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check_json_files():
    count = 0
    for ext in ("*.json", "*.mcmeta"):
        for path in sorted(ROOT.rglob(ext)):
            if ".git" in path.parts:
                continue
            raw = path.read_text(encoding="utf-8")
            json.loads(raw)
            count += 1
    return count


def check_yaml_files():
    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None

    count = 0
    for ext in ("*.yml", "*.yaml"):
        for path in sorted(ROOT.rglob(ext)):
            if ".git" in path.parts:
                continue
            raw = path.read_text(encoding="utf-8")
            for idx, line in enumerate(raw.splitlines(), 1):
                if "\t" in line:
                    raise ValueError(f"{path}:{idx} contains TAB character (YAML requires spaces)")
            if yaml is not None:
                yaml.safe_load(raw)
            count += 1
    return count


def check_skript_files():
    count = 0
    for path in sorted(ROOT.rglob("*.sk")):
        if ".git" in path.parts:
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, 1):
            if "\t" in line:
                raise ValueError(f"{path}:{idx} contains TAB character (use 4 spaces)")
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            if indent % 4 != 0:
                raise ValueError(f"{path}:{idx} indentation ({indent}) is not a multiple of 4 spaces")
            in_quote = False
            i = 0
            while i < len(stripped):
                ch = stripped[i]
                if ch == '"':
                    if i + 1 < len(stripped) and stripped[i + 1] == '"':
                        i += 2
                        continue
                    in_quote = not in_quote
                elif not in_quote and ch == "#":
                    break
                i += 1
            if in_quote:
                raise ValueError(f"{path}:{idx} has unclosed double-quote")
        count += 1
    return count


def main():
    j_cnt = check_json_files()
    y_cnt = check_yaml_files()
    s_cnt = check_skript_files()
    print(f"[OK] Validated {j_cnt} JSON/MCMETA files, {y_cnt} YAML files, and {s_cnt} Skript (.sk) files.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        sys.exit(1)
