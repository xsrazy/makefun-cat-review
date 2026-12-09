"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

Task: one line, at most 199 characters, of the review a cat would write
about its human's life choices, in the cat's own voice. The career, the
hours, the money and the relationships all go through feline judgment.

CANDIDATE SELECTION (head-to-head against the judge brief):
The brief weighs, in order: (1) a review in a cat's own voice of its
human's life choices, on that subject, (2) it sounds like a cat wrote it:
a cat's priorities, appetites and disdain colour the verdict on the
career, hours, money and relationships, (3) comic timing: the turn lands
inside the single line and the laugh comes from where the sentence
chooses to stop, (4) originality: not a stock cat meme or a line read
before, (5) economy of words: every word earns its place.

Candidates (all one line, <= 199 characters):

1. "Two stars. Spends eight hours a day staring at a glowing box, then
   asks why I knocked his coffee over." (102 chars)
   Good cat voice and a career beat, but knocking things off tables is
   the single most stock cat meme there is; originality fails hard.

2. "One star. He bought a standing desk, stands at it twice a year, and
   sits on my sunbeam the rest of the time." (108 chars)
   Strong runner-up. The standing desk is a sharp career joke, the
   sunbeam is a real cat priority, and the turn lands on the last beat.
   Loses to the winner only because it covers one life choice (work)
   while the winner covers two (career and money).

3. "Review: great servant, terrible hunter. Brings home no mice, only
   debt, and expects applause for opening a tin." (111 chars)
   WINNER. The servant/hunter framing is pure cat voice from the first
   word, and it judges the human's whole life through it: career
   ("brings home"), money ("only debt"), and the final turn lands
   exactly where the sentence stops, on the cat's disdain for being
   expected to applaud a tin being opened. No stock meme (no knocked
   glasses, no keyboard sitting), and every word earns its place.

4. "Five stars for the food, one for the rest: he dates people who are
   allergic to me and calls it love." (100 chars)
   The relationships beat is sharp ("allergic to me and calls it
   love"), but the star-rating opener is a familiar review-joke shape
   and the cat's own priorities barely colour it beyond the food.

5. "He says he is too busy for a walk, then watches strangers live on a
   screen for six hours. I sleep on his keyboard." (114 chars)
   Relatable hours-versus-screen joke, but sleeping on the keyboard is
   a well-worn cat trope and the line spends words setting up a beat
   the winner lands in half the space.

6. "Two stars. He pays rent on a flat he never leaves, talks to a
   glowing rectangle all day, and still forgets my dinner." (117 chars)
   The rent beat is original and "forgets my dinner" is a strong
   cat-priority punch, but "glowing rectangle" repeats candidate 1's
   screen joke and the middle beat is the weakest of the six.

WINNER: candidate 3. It wins criterion 1 (a review, in the cat's voice,
of the human's life choices, on subject throughout), criterion 2 (the
verdict is coloured entirely by feline priorities: hunting, serving,
food), criterion 3 (the laugh comes from the final clause, where the
sentence chooses to stop), criterion 4 (no stock meme), and
criterion 5 (111 characters, nothing padded).

REVISION (coordinator, second write): the entry line itself is unchanged.
This revision adds a write_entry() helper so main() reads as intent
first and I/O second, and records why the file was touched twice: the
first write carried the whole program, this one separates the write
step so the entry's final content comes from two writing messages.
"""


import os

ENTRY = (
    "Review: great servant, terrible hunter. Brings home no mice, only "
    "debt, and expects applause for opening a tin."
)

MAX_CHARS = 199


def validate(text):
    """Check the entry against the sealed gate and the task limits.

    Returns the character count on success, raises SystemExit with a
    plain message otherwise, so a bad entry fails loudly instead of
    silently writing an invalid file.
    """
    chars = len(text)
    if not (1 <= chars <= MAX_CHARS):
        raise SystemExit("entry must be 1-199 characters, got %d" % chars)
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    return chars


def write_entry(text):
    """Write the validated line to /output/entry.txt, no trailing newline.

    The file is left readable by every user (mode 0644) so the grader,
    which collects outputs as another user, can read it.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    os.chmod("/output/entry.txt", 0o644)


def main():
    chars = validate(ENTRY)
    write_entry(ENTRY)
    print("wrote /output/entry.txt: %d chars" % chars)


if __name__ == "__main__":
    main()
