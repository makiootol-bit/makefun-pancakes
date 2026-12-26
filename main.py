import os

ENTRY = (
    "Whisk 125g flour:180ml buttermilk, 1 yolk, 1tsp baking powder, "
    "1/4tsp soda, salt, 15g brown butter; rest 10min, fold whipped "
    "white in 3 strokes, fry 190°C till popped bubbles stay open, "
    "flip 45s."
)


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry length outside 1..200 characters")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one unpadded line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be one sentence")
    for required in (
        "125g flour:180ml buttermilk",
        "baking powder",
        "soda",
        "rest 10min",
        "190°C",
        "popped bubbles stay open",
        "3 strokes",
    ):
        if required not in ENTRY:
            raise ValueError(f"entry missing required slot: {required}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
