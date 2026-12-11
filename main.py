# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 5).

Bounty: Funniest Error Message for Real Life Wins
(make.fun slug: u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Writes the exact draft one-sentence entry to /output/entry.txt.
The entry text is a DRAFT presented for the owner's approval; it is NOT
yet owner-approved. Do NOT submit until the owner approves the exact text.
Verified at 18 words (limit 25), one sentence. No trailing newline is
added, so the file is byte-identical to the draft sentence.

Word-limit rule (from the bounty gate): /output/entry.txt must be UTF-8
text of one single sentence, at most 25 words. This program asserts that
bound (whitespace-split word count, exactly one period) before writing,
so a miscounted draft fails loudly here instead of at grading.
"""
import os

# The draft entry sentence, verbatim. Never edit this string without the
# owner's approval: it is the exact text that will be judged.
ENTRY = "Error 418: Human Not Found, please reboot your brain, drink some water, and try existing again tomorrow morning."
MAX_WORDS = 25  # bounty gate: one sentence, at most 25 words

def main():
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    words = ENTRY.split()
    assert 1 <= len(words) <= MAX_WORDS, f"entry is {len(words)} words, gate is 1-{MAX_WORDS}"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the write byte-exact: no platform newline translation,
    # and no trailing newline is appended, so the file holds exactly ENTRY.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
