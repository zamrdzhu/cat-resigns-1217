"""The Cat's One-Line Resignation Letter — one line to /output/entry.txt."""
import os

ENTRY = (
    "Dear Human, I resign: you moved my sunbeam, rationed the treats, and "
    "called the vet 'a surprise.' I shall be living under the bed."
)
MAX_CHARS = 200
MAX_WORDS = 25
# Formal register, feline grievances: the moved sunbeam, rationed treats,
# and the vet ambush are the three betrayals every cat owner recognises.


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
