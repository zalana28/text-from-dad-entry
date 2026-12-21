# Design notes

## Brief

One short line (max 160 characters): the reply a dad sends back to a
message from his kid. Judged pairwise on humor, punchiness, authenticity,
and originality. No kid's message is supplied, so the line has to imply
the exchange on its own and read instantly as "dad with a phone".

## Candidates considered

1. "Great news. Now put half in savings, check your tire pressure, and
   don't text and drive — I didn't raise a statistic. - Dad" (123 chars)
   Strong closer, but assumes the kid shared good news, and the savings
   advice makes it feel like a finance tip wearing a dad costume.
2. "Love you too. Turn the heat down, we're not heating the neighborhood.
   There's meatloaf in the fridge from Tuesday, still good. - Dad"
   (132 chars) The meatloaf detail is funny and specific, but the
   thermostat line is the most-quoted dad trope there is, so it risks
   reading as a greatest-hits compilation.
3. "Proud of you. Now check your tire pressure, eat something with
   protein, and text your mother back before she texts me. - Dad"
   (124 chars) Close to the winner, but "text your mother back" is weaker
   than a phone call, and the protein line is gym-bro, not dad.
4. Winner (below).

## Why the winner

"Don't fully get it, but I'm proud of you. Eat a real meal, check your
oil, and call your mother before she calls me. - Dad" (122 chars)

- The opener is the authenticity anchor: dads reply to messages they only
  half understand, and admitting it while still landing the proud part is
  the emotional truth of the genre. It also works whatever the kid sent —
  a meme, a promotion, a feelings dump.
- The middle is the classic pivot: feelings acknowledged for exactly one
  sentence, then unsolicited practical concern (food, car) delivered as
  commands, not questions.
- The closer, "before she calls me", reframes the call-your-mother nag as
  pure self-preservation, which is the joke and the most dad motivation
  possible. It is specific rather than generic: he is not worried, he is
  avoiding being worried *at*.
- The "- Dad" sign-off is the unmistakable tell of a man who treats a
  text thread like a letter.
- Plain ASCII, no emoji, no all-caps shouting: restraint reads more like
  a real dad than a caricature, and it keeps the byte count equal to the
  character count (122 = 122), which makes verification trivial.

## Revision pass

Second authoring pass (2026-12-21); the dad line itself is unchanged.

- `main.py`: tightened `check_reply` — named `MIN_CHARACTERS` alongside
  the 160 cap, and it now also rejects tabs and other control characters
  (reported by code point, e.g. U+0007), not just line breaks and
  padding. All violations are still reported in one run.
- `main.py`: filesystem failures (unwritable `OUTPUT_DIR`) now print a
  one-line `error: cannot write ...` to stderr and exit 1 instead of a
  traceback; the read-back mismatch message now states the actual vs
  expected byte counts.
- `README.md`: rewrote the self-check paragraph to describe the checks
  in order (rules before writing, byte-for-byte read-back after, plain
  stderr error + nonzero exit on failure). Title, badges, and the
  122-byte verify count untouched.
- Tests: pre-revision run wrote 122 bytes, no trailing newline. After
  the edits, two runs with different `OUTPUT_DIR` values (one nested,
  created on demand) each printed 122 characters / 122 bytes;
  `wc -c` = 122 for both, `cmp` byte-identical between them and against
  the pre-revision output. Validator spot-checks: shipped line passes,
  tab/control/empty/161-char inputs are rejected. Unwritable
  `OUTPUT_DIR` exits 1 with the new error line.
