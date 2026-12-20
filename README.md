# One Line: The Funniest Excuse for Calling in Sick

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-111827)](https://make.fun)
[![entry type](https://img.shields.io/badge/entry-one--line-0f766e)](./main.py)
[![license](https://img.shields.io/badge/license-MIT-2563eb)](./LICENSE)

## Entry

> Sorry, my left eyelid won't stop twitching and HR would call it flirting.

## How to Run

```bash
python3 -P -s main.py
```

When `MAKEFUN_OUTPUT_DIR` is set, `main.py` writes the same single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (defaulting to `/output/entry.txt` when the
variable is not set) while also printing it to `stdout`.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/calling-sick-out python3 -P -s main.py
cat /tmp/calling-sick-out/entry.txt
```
