# The 3-Minute Barista Cold Brew Concentrate Formula

A small Python program that writes one cold brew concentrate recipe
(178 characters: exact coffee and water grams, grind cue, steep time,
dilution ratio, and an anti-bitterness pro secret) to `/output/entry.txt`.

## Run

```bash
python3 main.py
```

For a local test with a different output location:

```bash
OUTPUT_PATH=/tmp/cold-brew-entry.txt python3 main.py
cat /tmp/cold-brew-entry.txt
```

Standard library only. MIT licensed; see `LICENSE`.
