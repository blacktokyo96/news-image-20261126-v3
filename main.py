"""Copy the supplied front page to /output/entry.png."""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bot_dir = os.environ["MAKEFUN_BOT_DIR"] if "MAKEFUN_BOT_DIR" in os.environ else here
    source = os.path.join(bot_dir, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print("Wrote %d bytes to %s" % (len(data), destination))
    return 0


if __name__ == "__main__":
    sys.exit(main())
