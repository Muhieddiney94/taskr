from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"


def test_readme_documents_how_to_run():
    text = README.read_text()
    assert "## How to run" in text
    assert "uv run taskr" in text
    assert "uv run pytest" in text
