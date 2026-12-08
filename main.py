"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes a compact, repeatable formula for making AI Shorts (60 seconds
or under) to /output/entry.txt, applied beat by beat to the example
Short "I Let My AI Farm a Testnet While I Slept". The entry is a
fixed, deterministic string: no input, no network, no randomness.
A built-in gate check refuses to write an entry that would fail the
competition gate (UTF-8 text, 1-280 characters, not only whitespace).
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm CU, 'My AI farmed overnight \u2014 then broke.' "
    "Loop: what broke? CAPS: word-by-word bold white, yellow $/times, "
    "low 3rd. BEATS 0-2 hook, 2-7 balance\u2191, 7-17 agent 02/03:30/05, "
    "17-23 fail, 23-30 balance now, 'tomorrow: fix?' "
    "TOOLS: Veo3+ElevenLabs+CapCut, 9:16/30fps."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-280 UTF-8 characters, not
    only whitespace, exactly one line."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and verify: the file the grader gates must be exactly
    # the entry that passed the self-check, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt != ENTRY")
    print(ENTRY)


if __name__ == "__main__":
    main()
