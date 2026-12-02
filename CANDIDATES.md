# Candidate pool — Sell Sunscreen to a Vampire

Twelve hand-written one-line pitches, each marked 0–10 on the brief's
four measures in order: sells, wit, persuasion, originality. Totals pick
the winner; a shorter line breaks any tie.

## The pool

| # | Line | Sells | Wit | Pull | Fresh | Total | Chars |
|---|------|------:|----:|-----:|------:|------:|------:|
| 1 | One dab at dawn and the sun stops being your enemy — SPF 5000, zero garlic, and a tan you can finally show off at noon. | 8 | 8 | 7 | 7 | 30 | 119 |
| 2 | You have outlived empires, plagues, and every vampire hunter in history; do not let a sunny Tuesday finish the job. | 8 | 9 | 6 | 8 | 31 | 115 |
| 3 | Our SPF 5000 does more than block the sun — it cancels your excuses for missing brunch, errands, and every daylight wedding. | 8 | 8 | 8 | 7 | 31 | 124 |
| 4 | No burns, no smoke, no sparkle, no garlic smell: one coat and you can stroll through noon like you own the place. | 9 | 7 | 8 | 8 | 32 | 113 |
| 5 | Six hundred years of dodging sunrises ends with a single bottle — rub it in and walk out glowing instead of smoking. | 7 | 8 | 7 | 8 | 30 | 116 |
| 6 | Dermatologists tested it on the undead: zero burns, zero smoke, and the only side effect is lunch outdoors in July. | 9 | 8 | 8 | 7 | 32 | 115 |
| 7 | **Vampire, for the price of one coffin lining, this sunscreen buys you six centuries of sunrises — less than a penny a dawn, and every dawn from now on is yours.** | 10 | 8 | 9 | 9 | **36** | 159 |
| 8 | Your skin has not seen daylight since 1423, so start with one bottle and by Friday you will be the vampire who lunches outside. | 7 | 8 | 7 | 7 | 29 | 127 |
| 9 | The sun is the one foe you never beat, so treat this bottle as the rematch — this time you walk away glowing, not smouldering. | 8 | 8 | 8 | 7 | 31 | 126 |
| 10 | Think of it as armour from a pharmacy shelf: invisible, unscented, and the first thing ever to make the sun back down. | 8 | 7 | 8 | 8 | 31 | 118 |
| 11 | Six centuries underground and you still flinch at a sunny window — one coat and you can nap in a sunbeam like a cat. | 7 | 9 | 7 | 8 | 31 | 116 |
| 12 | Keep the immortality and buy the bottle: our SPF 5000 turns your oldest enemy into your favourite weather. | 9 | 8 | 8 | 7 | 32 | 106 |

## Why #7 wins

It is the only line that does all four jobs the brief rewards: it names
the buyer ("Vampire"), names the product ("this sunscreen"), argues price
in the buyer's own terms (one coffin lining for six centuries of
sunrises, less than a penny a dawn), and closes on ownership ("every
dawn from now on is yours"). That is why it scores 10 on sells and 9 on
both persuasion and originality, four points clear of the nearest rival.

## Second pass

The first draft of the program scored the pool but trusted its own
totals: a tie on total and length would have silently kept the first
line, and the published line was checked only for naming the buyer and
the product. The revision added two hard gates after the first run: the
winner must be unique on its (total, length) key, and the published line
is re-checked against the brief's shape (character limit, exactly one
sentence) before it is written. The revision also corrected the
character counts in the table above, which were first estimated by hand
and then measured from the program itself. `publish` still proves the
file byte for byte: the file is read back and hashed, so a silent write
error cannot ship a different line.
