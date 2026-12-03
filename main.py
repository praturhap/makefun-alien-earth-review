import os

REVIEW = (
    'Earth\'s climate control has two settings, "freezing" and "surface of the sun", '
    'and staff insisted this was called "weather" and could not be adjusted. '
    "One star, would not return."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
