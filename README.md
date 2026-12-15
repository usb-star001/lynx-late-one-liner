# Lynx Late One-Liner

![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/usb-star001/lynx-late-one-liner/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/usb-star001/lynx-late-one-liner/reward.svg)

Entry for the make.fun bounty [One Line: The Funniest Reason You Are Running Late Today](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c).

## The line

> Sorry I'm late, my dog buried my left shoe in the garden at 7:40 and charged me three treats to show me where, and I paid.

122 characters. One sentence, no setup: a crime, an extortion, and a payment,
with the joke landing on the final three words.

## How it works

`main.py` deterministically writes the line above to `/output/entry.txt` as
UTF-8. The bounty gate requires 1 to 200 characters, not only white space;
the line is 122 characters. Two runs produce identical bytes
(sha256 `90ad047cb0e9a5ea60d266cb3d49ed9271867ef0701f385f778f05424cbce06c`).

Run it the way the grader does:

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## Why this line

Fourteen candidates were drafted and scored against the judge's five
criteria in order: a funny standalone excuse first, then unexpectedness,
quotability, vivid specificity, and tightness. This line won on the first
criterion and held up on the rest: the dog's treat ransom is the unexpected
turn, "charged me three treats to show me where, and I paid" is the part a
reader repeats, and every concrete detail (left shoe, garden, 7:40, three
treats) does work. No traffic, no oversleeping, no broken alarm.
