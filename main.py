"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt (UTF-8, one line).

The line: deadpan, flat, faintly passive-aggressive. The device has
been watching the driver circle their own house for twenty minutes
and quietly clocks out. The reader completes the joke.
"""

import os

ENTRY = "We have been driving past your house for twenty minutes. I am going to sleep now."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
