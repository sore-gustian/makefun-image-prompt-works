"""One reusable image prompt plus the concrete detail it forces."""

import os

ENTRY_TEXT = (
    "[subject], raking window light, dust drifting, scuffed edges, "
    "one frayed corner backlit, plain backdrop, no text\n"
    "Detail: frayed corner"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
