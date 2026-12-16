"""Auto-link first glossary-term occurrences in Markdown (code-safe)."""

from __future__ import annotations

import re


def _is_fence(line):
    return bool(re.match(r"^\s*(```|~~~)", line))


def _link_line(line, terms):
    """Replace first occurrence of each term outside inline code spans."""
    linked = set()
    out = []
    i = 0
    in_code = False
    text = line
    while i < len(text):
        if text[i] == "`":
            in_code = not in_code
            out.append(text[i])
            i += 1
            continue
        if in_code:
            out.append(text[i])
            i += 1
            continue
        matched = None
        for term in terms:
            if term.lower() in linked:
                continue
            pattern = r"\b" + re.escape(term) + r"\b"
            match = re.match(pattern, text[i:], re.I)
            if match:
                matched = (term, match)
                break
        if matched:
            term, match = matched
            linked.add(term.lower())
            out.append(f"[{match.group(0)}]({terms[term]})")
            i += len(match.group(0))
            continue
        out.append(text[i])
        i += 1
    return "".join(out), linked


def link_glossary(markdown, glossary):
    terms = sorted((str(k) for k in (glossary or {})), key=lambda t: -len(t))
    term_map_lower = {t.lower(): glossary[t] for t in terms}
    # _link_line looks up by exact term spelling; normalize keys to lower lookup
    output_lines = []
    in_fence = False
    linked_globally = set()
    lines = str(markdown).splitlines()
    for line in lines:
        if _is_fence(line):
            in_fence = not in_fence
            output_lines.append(line)
            continue
        if in_fence:
            output_lines.append(line)
            continue
        remaining = {
            t: term_map_lower[t.lower()] for t in terms if t.lower() not in linked_globally
        }
        new_line, linked = _link_line(line, remaining)
        linked_globally |= {x.lower() for x in linked}
        output_lines.append(new_line)
    return "\n".join(output_lines) + ("\n" if str(markdown).endswith("\n") else "")


def load_glossary(path):
    import json

    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, dict) and "terms" in data:
        return {str(k): str(v) for k, v in data["terms"].items()}
    return {str(k): str(v) for k, v in (data or {}).items()}
