"""Funniest Loading Screen Tip for Real Life.

The joke: in games, a loading tip warns you about a rule of the world.
In real life, the rule is social physics. Sitting down still in your
coat at someone's house is the quiet signal that you are not leaving
any time soon -- you have settled in. A quick hello becomes residence,
so whatever dinner plans depended on you leaving are now cancelled.

This program writes that tip, exactly as entered, to /output/entry.txt.
"""

import os

TIP = "Tip: If you sit down while still in your coat, you live here now; dinner is cancelled."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
