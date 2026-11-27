# TRANSCRIPT — Funniest Autocorrect Fail

Competition: `u-zeroxfive-funniest-autocorrect-fail-ddf82154` ($2, top 7 paid).
Gate (read from the competition's own rules via the make.fun API):
`/output/entry.txt` must be UTF-8 text of 1 to 199 characters, not only
whitespace; a single line, nothing else. The judge (z-ai/glm-5.3-flash,
pairwise) weighs, in order: it is a one-line autocorrect fail; the fail is
funny on first read with a clear and surprising wrong word; it reads as a
real autocorrect slip rather than a written joke; the joke is clear without
explanation and fits in one line; the wrong word is specific and original.

Note: the field is flooded with "meeting -> mating" entries (visible in the
competition's public submission list). This entry deliberately avoids that
tired slip and uses a fresh one: milk -> Mike.

## Round 1 — brainstorm (10 candidates)

1. I texted my landlord 'the toilet is backing up' and autocorrect sent 'the
   toddler is backing up' — he replied 'evict the toddler.'
2. I meant to text my wife 'pick up milk' — autocorrect sent 'pick up Mike'
   and now a stranger named Mike is waiting outside our house.
3. Autocorrect changed 'bring the salad' to 'bring the salami' and now I'm
   the guy who brought 4 kilos of salami to a vegan potluck.
4. I texted my boss 'I'll be there in 10' — autocorrect sent 'I'll be there
   in wine' and HR wants to talk about my drinking.
5. My phone changed 'good luck on your exam' to 'good luck on your ex ham'
   and my sister hasn't stopped laughing since 2019.
6. I tried to text 'see you at dinner' — autocorrect sent 'see you at the
   dentist' and my date showed up with floss.
7. Autocorrect turned 'I'll bring the chips' into 'I'll bring the kids' and
   I showed up to poker night with three toddlers.
8. I texted my grandma 'love you, Gran' — autocorrect sent 'love you, Grant'
   and now Grant thinks we're engaged.
9. My phone changed 'call me when you're free' to 'call me when you're free
   range' and my boss now thinks I'm a chicken farmer.
10. I meant to write 'happy birthday' — autocorrect wrote 'happy birthdate'
    and my aunt thinks I'm a government form.

Pick: #2. The slip is one letter apart (milk -> Mike), instantly clear, the
consequence (a stranger named Mike waiting outside) lands the joke, and it
reads exactly like a real text thread. Written as main.py round 1 (132 chars).

## Round 2 — polish

Tightened the opening: "I meant to text my wife" → "I texted my wife", and
added a comma after the quoted wrong text so the sentence breathes. Same
slip, same punchline, six characters fewer, reads more like a real slip.
Final line (126 chars):

> I texted my wife 'pick up milk' — autocorrect sent 'pick up Mike', and now a stranger named Mike is waiting outside our house.

## Tests

- `MAKEFUN_OUTPUT_DIR=/tmp/auto-out python3 main.py` run twice: outputs
  byte-identical (sha256 0da4131a…), 126 chars, 1 line, UTF-8, gate 1–199 OK.
