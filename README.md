# doc-glossary-linker

Auto-links the first occurrence of each defined glossary term in Markdown without touching code fences or inline code. A Python package for document parsing, diffing, and publishing that runs locally, with a test suite designed to pass completely offline.

## Problem

Glossaries only help if readers can click through. This linker turns first mentions into links while leaving code samples untouched.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Link a document:

```bash
doc-glossary-linker guide.md --glossary glossary.json --output linked.md
```

3. Python API:

```bash
python3 -c "from doc_glossary_linker import link_glossary; print(link_glossary('The API works', {'API': 'https://example.com/api'}))"
```

## Architecture

Scanning tracks fenced blocks (```/~~~) and inline code spans, matching terms case-insensitively at word boundaries, longest terms first. Each term links once per document; later mentions and code stay plain.

## Usage

```python
from doc_glossary_linker import link_glossary

linked = link_glossary(text, {"API": "https://example.com/api"})
print(linked)
```

CLI flags: positional `file` (or `-`), required `--glossary PATH`, and `--output/-o`.

## License

Apache-2.0. See [LICENSE](LICENSE).
