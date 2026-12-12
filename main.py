"""Write one honest wallet line to /output/entry.txt.

Deterministic, offline, stdlib only. The line is in the wallet's own
voice: payday money only passed through it, drained by rent, a Klarna
installment, a family loan coming due, and one delivery splurge,
leaving a humiliating remainder.
"""

import os

LINE = (
    "I'm not a wallet, I'm escrow with a zipper: yesterday rent took "
    "$1,450, Klarna $187, Mom collected her $300 'small loan,' DoorDash "
    "got $47 — now I'm guarding $3.18 like it pays for parking."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
