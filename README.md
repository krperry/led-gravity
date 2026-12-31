# LED Gravity

Mattel's Gravity of 1980, made again for blind and sighted players. You can
play it entirely by ear. Sighted players get a field made of lights. Both play
the same games by the same rules.

It has the three games of the original: Juggling, Coin Drop and Docking. There
are only three buttons.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-gravity/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

Choose Juggling, Coin Drop or Docking in the main menu, under Original game.
After Play, any of the three buttons starts it.

Juggling lasts 45 seconds. Three balls lie at the bottom. Press the button
under a ball to toss it up. Press again when it comes down, at the hit line or
below it. Each toss is a point.

The later you toss a ball, the higher it goes. But if you press before the hit
line or after the bottom, the ball bounces and comes to rest. Then you can
toss it again.

The three balls have notes, low on the left and high on the right. You hear a
note when a ball turns at the top. As it comes down it ticks in each row. The
ticks get brighter at the hit line. Toss it then!

Coin Drop has 25 coins. Each waits at the top, and then it falls fast. Press
the button under it. The sooner you catch it, the more points: 9 at the top,
and 1 at the bottom.

You hear where the coin waits, and a slide when it falls. Only your first
press counts, so don't press too soon.

At first all coins come on the left. After three catches in a row there are
two columns, and points count double. After three more there are three, and
they count three times. A miss takes a column away.

Docking has 9 levels of 20 seconds. Press any button to start. The target
moves down again and again. Your craft stands still until you press Right.
Right makes it faster, and Left slower.

The target ticks low, and your craft ticks high, with a lower note in each
lower row. When two bells sound, your craft is in the middle of the target.
Press the middle button to dock. It is easiest when both move at almost the
same speed.

Each docking is 100 points, and each second left on the last level that you
finish is 5 more. But don't dock too soon: in less than 1 second it costs 100
points, and on level 9 in less than 3 seconds it costs 90. Level 9 also has a
bonus of 10.

To ask: S for the score, T for the time or the coins that are left, and W for
where everything is.

| Key | What it does |
|---|---|
| Left Arrow | The left button |
| Down Arrow or Space bar | The middle button |
| Right Arrow | The right button |
| S | Score |
| T | Time, or the coins that are left |
| W | Where everything is |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original has the three
   games of 1980. Extended has the newer games.
3. **Original game** or **Extended game** chooses one of the games of that
   type.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Speed:** regular, half speed, 50 percent faster or super fast
- **Balls to juggle:** 3, 2 or 1
- **First level of Docking:** 1, 2, 3, 4, 5, 6, 7, 8 or 9

Only games with the original's own choices, which are named first, count for
its high scores.

The sounds and speech for blind players are on at first. Turn them off in
Settings, under Sounds for blind players, and only the sounds of the handheld
are left.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

Things fall down four tracks, eight rows each. The keys of the tracks are A,
S, D and F, from left to right. Each track has a note of its own, from low on
the left to high on the right.

A falling thing beats once in each row. Near the bottom the beat gets quicker:
one, one, one-two, one-two, one-two-three, **now**. Press on the now. A little
before or after is fine too.

- **Cell sorter:** cells fall. A round one has a round tone and goes left. A
  square one buzzes and goes right. Choose the track with A, S, D or F at any
  time. When the cell is at the bottom, press Left or Right Arrow.
- **Bounce relay:** when an orb is at the bottom, press the key of its track.
  The orb flies up, and you hear to which track it goes. On the easy level it
  stays on its track. On the standard and hard levels it may go to another
  one, and more orbs join in.
- **Docking rings:** a pod comes down while a ring moves along the bottom.
  Move the pod with Left and Right Arrow, or put it on a track with A, S, D or
  F. When it is at the bottom and above the ring, press Space.

## Keys of the extended games

| Key | What it does |
|---|---|
| A, S, D, F | The four tracks: choose a gate, throw up an orb, or move the pod |
| Left and Right Arrow | Send a cell into the left or right bin, or move the pod |
| Space bar | Dock the pod |
| Enter | Start, and go on after a game |
| G | Score, how many in a row, the speed, and the misses |
| W | What is falling and where, the ring, and your gate |
| Backspace, or Grave (`) | The last message again |
| Escape | Stop the game and open the game menu |
| F1 | What to do now. Press it again for the full help page. |

S is always a track here, never the score. The question keys change nothing,
but the game goes on while you listen. To take your time, press Escape first.

## Rules of the extended games

- **The window** is open for two rows: from one row before the beat at the
  bottom until one row after it. The yellow frame on the screen shows it.
- **Points:** a catch is 10 points, and 15 if it is exactly on the beat. A pod
  is 20, and 30 on the beat.
- **In a row:** every fifth catch in a row gives a bonus: 10, then 20, up to
  50.
- **Misses:** a thing that falls through, or a cell in the wrong bin. Five
  misses end the game.
- **Too early:** a key before the window is no miss, but it ends your row and
  locks that track for a third of a second. So pressing all the time does not
  help.
- **A bump:** if you press Space when the pod is not above the ring, your row
  ends, the controls lock for a third of a second, and the pod will be worth 5
  points less. You can try again while the window is open.
- **Speed:** after every 8 catches things fall 7 percent faster, down to a
  limit.

## Levels of the extended games

| Level | Seconds for a row | At the fastest | At the same time | Ring |
|---|---|---|---|---|
| Easy | 0.55 | 0.38 | 1 | Turns only at the ends |
| Standard | 0.45 | 0.27 | 2 | Turns only at the ends |
| Hard | 0.36 | 0.20 | 3 | May turn around anywhere |

A pod takes 1.4 times as long for each row, and there is only one at a time.
Two things never reach the bottom at the same moment, on any level.

## Practice for the extended games

Practice is slow, does not count misses against you, and ends after 12 things:
the relay and the sorter with one, two or four tracks, and docking with a ring
that rests or moves.

## Options of the extended games

All three extended games use the level. Practice is always easy.

- **Level:** easy; standard; hard. At first standard.
- **Practice:** Relay, one track; Relay, two tracks; Relay, four tracks;
  Sorter, one track; Sorter, two tracks; Sorter, four tracks; Docking, ring at
  rest; Docking, moving ring; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left | The left button. |
| Directional pad or left stick, down | The middle button. |
| Directional pad or left stick, right | The right button. |
| A | The middle button. After a game: go on. |
| B | The right button. |
| X | The left button. |
| Y | Where everything is. |
| Left bumper | Time, or the coins that are left. |
| Right bumper | Score. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Send a cell into the left or right bin, or move the pod. |
| A | Start, dock the pod, and go on after a game. |
| B or Y | Score, how many in a row, the speed, and the misses. |
| X | What is falling and where, the ring, and your gate. |
| Left bumper | Track 2. |
| Right bumper | Track 3. |
| Left trigger | Track 1, far left. |
| Right trigger | Track 4, far right. |
| Right stick, left and right | Choose a character. Press the stick to type it. The four tracks: choose a gate, throw up an orb, or move the pod. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Gravity`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono takes the pan away. The notes still tell the
  four tracks apart.
- Sound delay: makes up for headphones that play late. Wireless ones often do.
  The game then takes the beat to be when you hear it.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDGravitySetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `original.py`: starts the original or an extended game
- `game.py`: the rules of the extended games
- `LICENSE`: the MIT license
- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Gravity is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
