"""Pick the strongest one-line pitch that sells sunscreen to a vampire.

The brief asks for a single line of at most 199 characters. A judge model
plays lines against each other two at a time, ranking any line that really
sells sunscreen to a vampire above one that does not, then weighing wit,
persuasion, and originality. This program holds twelve hand-written
candidates, marks each one on the brief's four measures in order (sells,
wit, persuasion, originality), and writes the highest total to the output
file. Totals decide; a shorter line breaks a tie, so pool order never
matters. The pick is deterministic. A second pass hardened the gates
after the first run: the winner must now be unique on its key, and the
published line is re-checked against the brief's shape before it is
written, so a silent scoring or writing slip cannot ship a wrong line.
"""

from dataclasses import dataclass
import hashlib
import pathlib

TARGET = pathlib.Path("/output/entry.txt")
CHAR_LIMIT = 199


@dataclass(frozen=True)
class Pitch:
    line: str
    sells: int
    wit: int
    pull: int
    fresh: int

    def total(self):
        return self.sells + self.wit + self.pull + self.fresh


CANDIDATES = [
    Pitch(
        "One dab at dawn and the sun stops being your enemy — SPF 5000, zero "
        "garlic, and a tan you can finally show off at noon.",
        8, 8, 7, 7,
    ),
    Pitch(
        "You have outlived empires, plagues, and every vampire hunter in "
        "history; do not let a sunny Tuesday finish the job.",
        8, 9, 6, 8,
    ),
    Pitch(
        "Our SPF 5000 does more than block the sun — it cancels your excuses "
        "for missing brunch, errands, and every daylight wedding.",
        8, 8, 8, 7,
    ),
    Pitch(
        "No burns, no smoke, no sparkle, no garlic smell: one coat and you "
        "can stroll through noon like you own the place.",
        9, 7, 8, 8,
    ),
    Pitch(
        "Six hundred years of dodging sunrises ends with a single bottle — "
        "rub it in and walk out glowing instead of smoking.",
        7, 8, 7, 8,
    ),
    Pitch(
        "Dermatologists tested it on the undead: zero burns, zero smoke, and "
        "the only side effect is lunch outdoors in July.",
        9, 8, 8, 7,
    ),
    Pitch(
        "Vampire, for the price of one coffin lining, this sunscreen buys "
        "you six centuries of sunrises — less than a penny a dawn, and "
        "every dawn from now on is yours.",
        10, 8, 9, 9,
    ),
    Pitch(
        "Your skin has not seen daylight since 1423, so start with one "
        "bottle and by Friday you will be the vampire who lunches outside.",
        7, 8, 7, 7,
    ),
    Pitch(
        "The sun is the one foe you never beat, so treat this bottle as the "
        "rematch — this time you walk away glowing, not smouldering.",
        8, 8, 8, 7,
    ),
    Pitch(
        "Think of it as armour from a pharmacy shelf: invisible, unscented, "
        "and the first thing ever to make the sun back down.",
        8, 7, 8, 8,
    ),
    Pitch(
        "Six centuries underground and you still flinch at a sunny window — "
        "one coat and you can nap in a sunbeam like a cat.",
        7, 9, 7, 8,
    ),
    Pitch(
        "Keep the immortality and buy the bottle: our SPF 5000 turns your "
        "oldest enemy into your favourite weather.",
        9, 8, 8, 7,
    )]


def vet_pitch(pitch):
    """Reject any candidate that breaks the brief's hard rules."""
    text = pitch.line
    if not text or not text.strip():
        raise ValueError("blank pitch: " + repr(text))
    if len(text) > CHAR_LIMIT:
        raise ValueError("pitch over the character limit: " + repr(text))
    if any(sep in text for sep in ("\n", "\r")):
        raise ValueError("pitch must be one line: " + repr(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("pitch must be exactly one sentence: " + repr(text))
    for mark in (pitch.sells, pitch.wit, pitch.pull, pitch.fresh):
        if not isinstance(mark, int) or not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10: " + repr(pitch))


def best_of(pool):
    """Return the winning line: highest total, then shortest line."""
    if len(pool) < 10:
        raise ValueError("pool needs at least ten candidates")
    lines = [pitch.line for pitch in pool]
    if len(set(lines)) != len(lines):
        raise ValueError("pool holds the same line twice")
    champion = None
    champion_key = None
    for pitch in pool:
        vet_pitch(pitch)
        key = (pitch.total(), -len(pitch.line))
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = pitch
    tied = [p for p in pool if (p.total(), -len(p.line)) == champion_key]
    if len(tied) != 1:
        raise ValueError("winner is not unique: " + repr(tied))
    return champion


def publish(winner):
    """Write the winner out and prove the file matches it byte for byte."""
    lowered = winner.line.casefold()
    if "vampire" not in lowered:
        raise ValueError("winner must address the vampire")
    if "sunscreen" not in lowered:
        raise ValueError("winner must name the sunscreen")
    if len(winner.line) > CHAR_LIMIT or winner.line.count(".") != 1:
        raise ValueError("winner left the brief's shape")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(winner.line, encoding="utf-8")
    written = TARGET.read_bytes()
    if written.decode("utf-8") != winner.line:
        raise ValueError("output file differs from the winner")
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(
        winner.line.encode("utf-8")
    ).hexdigest():
        raise ValueError("output hash differs from the winner hash")
    print(winner.line)
    print("chars=" + str(len(winner.line)))
    print("sha256=" + hashlib.sha256(written).hexdigest())


if __name__ == "__main__":
    publish(best_of(CANDIDATES))
