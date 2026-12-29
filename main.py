import os

SENTENCE = (
    "Sorry, Dana, the bailiff auctioned your sofa Tuesday for $40, "
    "Mr Okafor bought the rug, and we now belong to your creditors."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("belong to your creditors.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
