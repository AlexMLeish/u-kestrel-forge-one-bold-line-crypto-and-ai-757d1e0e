"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The prediction: in 2027 the first smart-contract exploit written entirely by
an AI agent drains more than $100 million from a DeFi protocol. It commits to
a concrete, checkable outcome (an AI-authored exploit, a $100M+ drain, a DeFi
protocol, inside 2027) instead of a safe consensus take or a slogan. The
field is crowded with agent-wallet and agent-treasury lines; this is the
attack side of AI-written code, a lane no other sampled entry occupies.

Standard library only. No network, no randomness, no arguments: the output
is the same on every run.
"""

import os

# The entry: one line, no trailing newline, well inside the 1-200 char gate.
PREDICTION = (
    "In 2027, the first smart-contract exploit written entirely by an AI "
    "agent drains more than $100 million from a DeFi protocol."
)


def output_path():
    """Where the entry text goes: the grader's output dir, default /output."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    line = PREDICTION
    if not line.strip():
        raise SystemExit("prediction is empty")
    if len(line) > 200:
        raise SystemExit("prediction exceeds 200 characters")
    if "\n" in line:
        raise SystemExit("prediction must be a single line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
