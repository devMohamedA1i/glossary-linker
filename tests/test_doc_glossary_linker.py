import json

from doc_glossary_linker import link_glossary
from doc_glossary_linker.cli import main

GLOSSARY = {"API": "https://example.com/api", "cache": "https://example.com/cache"}
DOC = (
    "# Guide\n\n"
    "The API uses a cache. The API cache again.\n\n"
    "```\nThe API in code stays plain.\n```\n\n"
    "Inline `API` code also stays.\n"
)


def test_first_occurrence_only_outside_code():
    out = link_glossary(DOC, GLOSSARY)
    assert out.count("[API](https://example.com/api)") == 1
    assert out.count("[cache](https://example.com/cache)") == 1
    assert "The API in code stays plain." in out
    assert "Inline `API` code also stays." in out


def test_cli(tmp_path, capsys):
    doc = tmp_path / "doc.md"
    doc.write_text(DOC)
    glossary = tmp_path / "glossary.json"
    glossary.write_text(json.dumps(GLOSSARY))
    assert main([str(doc), "--glossary", str(glossary)]) == 0
    assert "[API](https://example.com/api)" in capsys.readouterr().out
