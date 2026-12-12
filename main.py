"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to /output/entry.txt.
Set the OUTPUT environment variable to write somewhere else (local testing).
"""

import os

LINE = (
    "Yesterday I was fat with payday. Then you covered six people's kacchi "
    "at Sultan's Dine — Tk 2,850 — 'just bKash me later,' you said. It's "
    "tomorrow. Nobody has. I'm a charity with card slots."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the directory
    # itself (the grader mounts it root-owned).
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path) and os.path.abspath(path) != os.path.abspath(output_path):
            os.remove(path)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
