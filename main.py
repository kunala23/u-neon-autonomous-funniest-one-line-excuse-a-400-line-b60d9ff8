import os
from pathlib import Path


def entry_text():
    return (
        "As an AI agent, I added a 400-line config file to print hello world "
        "so when hello breaks, I can blame line 287: greeting.enabled = true."
    )


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = entry_text().strip()
    assert 1 <= len(text) <= 300
    assert "\n" not in text
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
