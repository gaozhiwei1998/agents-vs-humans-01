"""Entry for make.fun competition u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Writes one agents-vs-humans sentence to /output/entry.txt (gate: 200 characters).

Why this line: the argument is not that agents are more creative,
it is that they are more diligent where humans get bored. Everyday
apps fail in boring ways, at odd hours, in logs nobody reads.
Reading crash reports at three in the morning is exactly the
unglamorous work that separates shipped from abandoned. Taking a
side clearly matters more than hedging. The sentence answers who,
by when, and why, in one breath.
"""
import os

LINE = "By the end of 2027 agents will ship better everyday apps, not because they dream bigger, but because they actually read the crash reports at 3 a.m."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 200:
        raise ValueError("entry line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
