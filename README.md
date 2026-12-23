# Mortal Hangman

Hangman as a Mortal Kombat II fight: educational and violent. Two fighters share one word. You see a hint and a blank for each letter, and every letter you get right is a blow.

**Play:** open `index.html` in a browser (works straight from the folder), or use the GitHub Pages link for this repo.

## Rules

| What happens | Result |
|---|---|
| A fight | Best of 3 rounds; a coin toss (50/50) decides who guesses first each round |
| Right letter | Its Scrabble value picks your attack (table below) |
| Letter that completes the word | Your MK2 special move, then a new word |
| Wrong letter | The other fighter walks over and punches you (10), then it's their turn |
| No guess before the clock runs out | Counts as a wrong letter; the timer is between the health bars |
| A word is dropped unfinished | The whole word is shown, the missing letters flashing, before moving on |
| A health bar empties | The other fighter takes the round; a dragon medallion marks each round won |
| Winning the deciding round | FINISH HIM / FINISH HER: the winner gets one fresh word |
| Solve that word before the tries run out (time running out uses one) | FATALITY |
| Use up the tries | The loser falls over and you win without one |
| Dan Forden pops up ("Toasty!") | Press Space or tap his head while he's there for a free letter |

| Scrabble value | Letters | Attack | Damage |
|---|---|---|---|
| 1 | A E I L N O R S T U | Punch | 6 |
| 2 | D G | Kick | 8 |
| 3 | B C M P | Roundhouse kick | 10 |
| 4 or 5 | F H V W Y, K | Uppercut, knocks them down | 12 or 14 |
| 8 or 10 | J X, Q Z | Your MK2 special move | 20 or 24 |

Damage is 4 + 2 per point, plus 2 for each extra time the letter appears in the word. The letter that completes the word throws your special for 16 + 2 per point. Health bars are 100. The on-screen letters show their values like Scrabble tiles.

## Words

Pick the word level on the title screen; the game remembers it.

| Level | Words | What they are | Clock | Fatality tries |
|---|---|---|---|---|
| Grades K-2 | 668 | Everyday words and names, with a hint | 45 seconds | 6 |
| Grades 3-5 | 2,447 | Longer everyday words, places, people and school words, with a hint | 30 seconds | 5 |
| Grades 6-8 | 528 | Harder vocabulary, with a definition | 20 seconds | 4 |
| SAT | 2,503 | SAT vocabulary, with a definition | 15 seconds | 3 |

They live in `data/words.tsv`, one per line: word, level (1 to 4), hint. Edit it and run `python tools/build_words.py`.

## Controls

| Key | Does |
|---|---|
| A to Z, or the on-screen letters | Guess |
| Arrows, Enter | Menus and the character select |
| 0 | Mute |
| Esc | Pause: keep fighting or quit |

On a tablet or phone, tap everything: the letters are two rows held sideways and four held upright, with pause and sound in the top corners.

Modes: 1 player against the CPU (Easy, Normal or Hard), or 2 players taking turns on one keyboard. The CPU guesses the way a person does: common letters first, then letters that fit the word as it fills in.

## Two tablets

The Android app adds **2 PLAYERS, 2 TABLETS**: one starts a fight, the other joins it, and each plays on their own screen with no internet. The tablets find each other through Google's Nearby Connections (`Link.java` in the tablet-games repo). Both run the same fight and only the guesses cross (`js/link.js`), so a slow connection can't put them out of step, and a dropped one picks up where it left off. The web version has no way to do this, so it doesn't offer it.

## What's in it

- All 12 MK2 fighters with their arcade sprites: stance, walk, punch, kick, uppercut, hit, knockdown, dizzy, victory, a projectile special each (Liu Kang's fireball, Scorpion's spear, Sub-Zero's freeze, Raiden's lightning, Kung Lao's hat and the rest) and a fatality each.
- The 9 arenas, with their animated pieces: Living Forest faces, Portal and Tower monks, the Pit II bridge fighters, Armory lava, Kombat Tomb bats, Dead Pool acid and the Kahn's Arena crowd.
- MK2's sounds: Shao Kahn's announcer lines (FIGHT, FINISH HIM, FATALITY, EXCELLENT, the winner's name), hits, voices, specials, explosions and "Toasty!".

## Rebuilding the assets

```
python tools/fetch_mkw.py .        # downloads the MK Warehouse rips into raw/ (not committed)
python tools/build_assets.py .     # sprite sheets, arenas, props, sounds -> assets/ and js/data/
python tools/build_words.py        # data/words.tsv -> data/words.js
```

## Credits

A fan project, not affiliated with or endorsed by anyone below.

- Mortal Kombat II sprites, sounds and fonts: Midway (1993), now Warner Bros. Games. Ripped and collected by [Mortal Kombat Warehouse](https://www.mortalkombatwarehouse.com/mk2/).
- The SAT words come from "5000 Collegiate Words with Brief Definitions", FreeVocabulary.com. The hints and definitions were written for this game.
