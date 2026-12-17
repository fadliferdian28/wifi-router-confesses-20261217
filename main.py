"""Write the router's one-line confession to the output directory."""

import os

ENTRY = (
    "I die at the movie's climax every night because you've thanked "
    "the TV for six years and still call me 'the internet box.'"
)


def main():
    """Write ENTRY directly to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
