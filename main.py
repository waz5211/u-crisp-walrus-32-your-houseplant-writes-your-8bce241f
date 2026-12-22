import os

LINE = (
    "2/5 Below Expectations: waters in pre-holiday guilt sprints, "
    "reassigned my sunny sill to a router, calls yellow leaves "
    "'quiet quitting.' Core strength: buying my replacement. "
    "PIP recommended."
)


def main() -> None:
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
