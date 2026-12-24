"""Write the one-line egg breakfast entry to /output/entry.txt."""

import os

ENTRY = (
    "Fry the egg in chilli crisp until the edges lace and crisp, "
    "spoon the crunchy chilli oil over the runny yolk, then finish "
    "with flaky salt and a squeeze of lime."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
