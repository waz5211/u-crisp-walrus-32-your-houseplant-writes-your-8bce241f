import os

LINE = "Below Expectations: waters in pre-holiday crisis sprints, gave my sunny sill to a router, calls my yellow leaves 'quiet quitting.' Recommend a PIP and weekly check-ins he will also miss."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
