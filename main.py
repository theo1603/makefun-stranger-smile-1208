"""One sentence that makes a stranger smile.

Candidates considered:
1. "Somewhere, a dog you have never met is having the best day of its
   life, and it would absolutely lose its mind if you walked in."
   Warm and instantly visual, but dogs doing joyful chaos is a familiar
   internet joke; the reader smiles at the dog, not at themselves.
2. "You have survived every awkward wave at someone who wasn't waving
   at you, which means your record remains undefeated."
   Funny and specific, but it opens on embarrassment and the warmth only
   arrives as a consolation prize.
3. "A stranger once held a door for someone who held a door for someone
   who is now, indirectly, holding this sentence open for you."
   Clever chain, but a little pleased with its own construction; the
   feeling is admiration rather than a smile.
4. "Somewhere, you're the main character in a stranger's story about
   the kind person they saw today — and you didn't even know you were
   auditioning."

Why the final won: it quietly promotes the reader from background extra
in everyone else's day to the kind person someone else remembers, then
lands the joke on "auditioning" — they earned the role without trying.
That is warmth with a specific, surprising turn, not a greeting-card
claim that they are wonderful in the abstract. Revision: v1 opened
"You might be ... a kind person ... , and"; v2 opens on "Somewhere,"
to set a scene, drops the hedge to "you're" and "the kind person" so
the compliment is asserted rather than suggested, and swaps the comma
for an em dash so there is a beat before the punchline.
"""

import os

SENTENCE = (
    "Somewhere, you're the main character in a stranger's story about "
    "the kind person they saw today — and you didn't even know you "
    "were auditioning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
