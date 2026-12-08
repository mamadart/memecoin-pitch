"""Read the memecoin pitch from entry.txt and write it to /output/entry.txt."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the copy is byte-identical to the source entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "output does not match entry.txt"


if __name__ == "__main__":
    main()
