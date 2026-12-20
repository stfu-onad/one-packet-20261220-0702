import os

SENTENCE = (
    "Stir in a teaspoon of black garlic oil, garlic fried in sesame oil "
    "until mahogany, and the broth turns smoky, nutty and silky-deep, "
    "clinging to each strand like a ramen-ya bowl."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
