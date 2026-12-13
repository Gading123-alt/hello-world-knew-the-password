import os
from pathlib import Path

ENTRY = (
    "The config is 400 lines because line 12 once printed 'hello world' "
    "in prod at 3 a.m., and legal now requires every greeting to arrive "
    "with witnesses. The other 399 lines are their statements."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 300
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
