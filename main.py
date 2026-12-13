import os
from pathlib import Path

ENTRY = (
    "After staging greeted our CEO by his password, I added "
    "`audience.exclude_ceo_password=true` and 399 lines so Hello World "
    "could never say it again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
