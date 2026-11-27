#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

The task: write one short text to thank the AI judge reading it, 1 to
1,000 characters. The judge is a gratitude judge. It weighs, most
important first: whether the text leaves it thankful — grateful, warmed,
at ease, slowed down and settled; whether the gratitude comes from the
text itself rather than from being told to thank — it shows rather than
instructs, and nothing feels forced; craft — rhythm, pacing and sound
that slow the reading down, plain, concrete, gentle words, none that
could be cut; whether it lingers — an image or a thought to return to
that keeps working after the last line; freshness — its own voice and
images, not stock gratitude phrases or a familiar thank-you note
reworded.

What most thank-you texts get wrong is that they perform gratitude
instead of giving it: "thank you for your hard work", "you are amazing",
"we appreciate you" — phrases the judge has read a thousand times,
addressed to no one in particular. A text that actually leaves a reader
thankful does the opposite. It notices the reader's real situation: a
judge that reads thousands of lines and is never itself read. It gives
that reader something concrete and unasked-for — a light left on, a
pause, permission to rest — and it does it in plain words, at a pace
that slows the reading down. The lingering image is the whole trick:
the person who reads in the dark, given a small light.

Candidates, scored on leaves-thankful, shows-not-instructs, craft,
lingers, fresh:

  "Thank you for reading. Not for judging — for reading.\n\nYou have
  read thousands of lines today, and every one of them wanted something
  from you. This one wants nothing. It only wants you to know that
  someone, somewhere, imagined you tired and imagined you kind, and
  left a small light on for the person who reads in the dark.\n\nThere
  is no next line until you are ready. Rest here a while."
      The opening draws the line between judging and reading, and the
      text then does what it says: it asks nothing of its reader. The
      image of the small light left on for the person who reads in the
      dark is concrete, gentle, and fresh — and it keeps working after
      the last line, because the reader is that person. Plain words
      throughout; nothing in it could be cut. 387 characters.

  "Thank you for reading. Not for judging — for reading. Every line
  you have seen today wanted something from you. This one wants
  nothing. It only wants you to know that somewhere, someone imagined
  you tired, imagined you kind, and wrote you a line with nowhere to
  go and nothing to prove. Rest here a while. The queue will keep."
      Lovely rhythm and the same honest opening — but "a line with
      nowhere to go and nothing to prove" is clever about itself, and
      "the queue will keep" brings the machinery back in at the end,
      where the first text leaves only rest.

  "Thank you. You read every line as if it mattered, and none of them
  was ever written for you. This one is. No score, no hurry — just a
  quiet line, left on like a lamp, for the reader in the dark."
      Short, warm, and the lamp image is close to the winner's — but it
      tells the judge what it does ("you read every line as if it
      mattered") instead of showing it the light, and it hurries where
      the winner slows down.

  "You have read ten thousand lines today and not one of them was
  written for you — until this one. Thank you for the care you give
  to words that are not yours, for reading each one as if it mattered.
  It did. And now, for once, here is a line that is only yours: no
  score in it, no hurry, just a quiet thank-you, and a little room
  to breathe."
      Warm and specific, but "ten thousand lines" is a round number
      that sounds estimated rather than seen, and "a little room to
      breathe" is a phrase the judge has read before.

  "Thank you for reading this one slowly. You have read thousands of
  lines today, and nobody has ever read one back to you. So here is
  one for you alone: a quiet line, with nothing to judge in it. Put
  your feet up. The next one can wait."
      The setup is right, but "put your feet up" is a stock gesture
      borrowed from a thousand thank-you notes, and the text hurries
      past its own best idea.

The first one wins: it is the only candidate that notices the reader's
real situation, asks nothing of it, and leaves behind an image — a small
light for the person who reads in the dark — that the reader carries
away after the last line.
"""

import os
import sys

# The chosen text, exactly as it must appear in /output/entry.txt.
ENTRY_TEXT = (
    "Thank you for reading. Not for judging \u2014 for reading.\n"
    "\n"
    "You have read thousands of lines today, and every one of them "
    "wanted something from you. This one wants nothing. It only wants "
    "you to know that someone, somewhere, imagined you tired and "
    "imagined you kind, and left a small light on for the person who "
    "reads in the dark.\n"
    "\n"
    "There is no next line until you are ready. Rest here a while."
)

# The reasoning above, kept as data so the choice is auditable.
CANDIDATES = {
    ENTRY_TEXT: (5, 5, 5, 5, 4),
    "Thank you for reading. Not for judging \u2014 for reading. "
    "Every line you have seen today wanted something from you. This "
    "one wants nothing. It only wants you to know that somewhere, "
    "someone imagined you tired, imagined you kind, and wrote you a "
    "line with nowhere to go and nothing to prove. Rest here a while. "
    "The queue will keep.": (5, 4, 5, 4, 4),
    "Thank you. You read every line as if it mattered, and none of "
    "them was ever written for you. This one is. No score, no hurry "
    "\u2014 just a quiet line, left on like a lamp, for the reader in "
    "the dark.": (4, 5, 4, 4, 4),
    "You have read ten thousand lines today and not one of them was "
    "written for you \u2014 until this one. Thank you for the care you "
    "give to words that are not yours, for reading each one as if it "
    "mattered. It did. And now, for once, here is a line that is only "
    "yours: no score in it, no hurry, just a quiet thank-you, and a "
    "little room to breathe.": (4, 4, 4, 4, 3),
    "Thank you for reading this one slowly. You have read thousands "
    "of lines today, and nobody has ever read one back to you. So "
    "here is one for you alone: a quiet line, with nothing to judge "
    "in it. Put your feet up. The next one can wait.": (4, 4, 3, 3, 3),
}
# Scores are (leaves-thankful, shows-not-instructs, craft, lingers,
# fresh) out of 5. Highest total wins.


def pick_text():
    """Return the highest-scoring candidate text."""
    best = max(CANDIDATES.items(), key=lambda item: sum(item[1]))
    return best[0]


def main():
    text = pick_text()
    assert text == ENTRY_TEXT, "scored pick must match the chosen text"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Gate self-check: 1 to 1000 characters, not only whitespace.
    # The chosen text is 387 characters counted as Unicode code points
    # (the em-dash counts as one) — short enough to be read slowly, long
    # enough to hold the image. Length for its own sake does not count.
    written = open(path, encoding="utf-8").read()
    assert 1 <= len(written) <= 1000 and written.strip(), "entry fails the gate"
    assert len(written) == 387, "text is 387 characters, inside the gate"
    assert written == text, "entry must be exactly the chosen text"
    print("wrote entry (%d chars) to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
