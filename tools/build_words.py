#!/usr/bin/env python3
"""Turn data/words.tsv into data/words.js, the file the game loads.

data/words.tsv is the one to edit: WORD <tab> LEVEL <tab> CLUE, one per line.
Levels: 1 = K-2, 2 = grades 3-5, 3 = grades 6-8, 4 = SAT.

    python tools/build_words.py

It stops if a word repeats, has anything but letters, or its clue contains the word.
"""
import json
import pathlib
import re
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / 'data'

rows, seen, bad = [], set(), []
for n, line in enumerate((DATA / 'words.tsv').read_text(encoding='utf-8').splitlines(), 1):
    if not line.strip():
        continue
    parts = line.split('\t')
    if len(parts) != 3:
        bad.append(f'line {n}: expected WORD, LEVEL and CLUE')
        continue
    word, level, clue = parts[0].strip().upper(), parts[1].strip(), parts[2].strip()
    if not re.fullmatch('[A-Z]{3,16}', word):
        bad.append(f'line {n}: {word}: letters only, 3 to 16 of them')
    if level not in ('1', '2', '3', '4'):
        bad.append(f'line {n}: {word}: level must be 1 to 4')
    if word in seen:
        bad.append(f'line {n}: {word} is already in the list')
    if re.search(r'\b' + word + r'(S|ES|ED|ING)?\b', clue.upper()):
        bad.append(f'line {n}: the clue for {word} says the word')
    if not clue or len(clue) > 90:
        bad.append(f'line {n}: {word}: clue must be 1 to 90 characters')
    seen.add(word)
    rows.append([word, clue, int(level) if level.isdigit() else 0])

if bad:
    sys.exit('\n'.join(bad))

out = '// Generated from data/words.tsv by tools/build_words.py. Edit the .tsv, not this file.\nwindow.WORDS = [\n'
out += ',\n'.join('  ' + json.dumps(r, ensure_ascii=False) for r in rows) + '\n];\n'
(DATA / 'words.js').write_text(out, encoding='utf-8', newline='\n')
print(len(rows), 'words:', ', '.join(f'level {k}: {sum(r[2] == k for r in rows)}' for k in (1, 2, 3, 4)))
