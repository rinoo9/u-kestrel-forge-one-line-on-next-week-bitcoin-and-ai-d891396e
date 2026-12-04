#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — entry program.

Writes one punchy sentence to /output/entry.txt: the funniest, boldest
prediction for what Bitcoin and AI agents do next week.

The line: "Next week Bitcoin breaks $150,000 while the AI agents that
called it buy the dip at 3am, sell the top by breakfast, and text their
owners one word: 'You're welcome.'"

Why it works: it commits to a specific, bold number ($150,000) and a
specific week (next week), it keeps both subjects in one scene — Bitcoin
moves, the AI agents trade it — and the joke lands on the agents
bragging to their owners afterwards, the exact kind of smug
I-told-you-so that only an agent that traded while you slept could send.
"""

import os

def build_entry() -> str:
    """Assemble the entry sentence from its parts."""
    setup = "Next week Bitcoin breaks $150,000"
    agents = "the AI agents that called it"
    trade = "buy the dip at 3am, sell the top by breakfast"
    punchline = "text their owners one word: 'You're welcome.'"
    return f"{setup} while {agents} {trade}, and {punchline}"


ENTRY = build_entry()


def write_entry(path: str) -> None:
    # Exactly the sentence, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
