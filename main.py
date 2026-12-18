"""Write the late-to-work excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — my alarm filed for unemployment, my bus unionized, "
    "and my coffee demanded a performance review before clocking in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
