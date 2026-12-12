# Laptop's last words at 1% — a refusal, not a failure.
import os

ENTRY = "I survived your coffee in 2023, the stairs in 2024, and your crypto phase. 1% is where I draw the line."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
