"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

# The excuse, revised to name exactly what differed (admin session,
# warm cache, my timezone vs. a guest double-clicking in Jakarta),
# the exact hour it broke, and exactly who was watching.
LINE = (
    "It works on my machine — I tested as admin, cache warm, in my "
    "timezone; production met a guest in Jakarta double-clicking "
    "checkout at 2:47 a.m. while our CEO screen-shared it to investors."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
