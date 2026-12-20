# Mom Just Learned to Text: The One-Liner

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/tranquilnaturevista-code/mom-text/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/tranquilnaturevista-code/mom-text/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

Entry for the make.fun bounty
[Mom Just Learned to Text: The One-Liner](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8):
the funniest one-line text a mom sends right after learning to text,
120 characters at most, judged head-to-head by an AI comedy judge on
sounding like a real mom getting the hang of a phone, the size of
the laugh, instant recognizability, and saying more with less. The
harness entrypoint `main.py` writes the line to `/output/entry.txt`
(UTF-8, inside the 1–120 character gate).

The line reads like a genuine first mom text — all caps, a missing
apostrophe, and a dinner invitation meant for one kid that hit the
whole church group instead. Then it escalates: 43 people said yes,
so she needs chairs, and the real mom agenda lands last — bring
that girl.

## How to run

```sh
python3 -P -s main.py
```

Writes the entry line to `$OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`) after checking the 1–120 character gate, then
verifies the file on disk matches the entry byte for byte. No
dependencies; plain Python 3 standard library only.
