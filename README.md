# LED Gravity

Three reflex games of falling lights in the style of the LED handhelds of
about 1980. Sort falling cells into two bins, keep orbs bouncing, and guide
cargo pods into a moving ring. Everything falls on a steady beat, and the beat
gets faster.

You can play it entirely by ear. Sighted players see four tracks of lights.
Both play the same games by the same rules.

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

New to the game? Open Practice, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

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

## Keys

| Key | What it does |
|---|---|
| A, S, D, F | The four tracks: choose a gate, throw up an orb, or move the pod |
| Left and Right Arrow | Send a cell into the left or right bin, or move the pod |
| Space bar | Dock the pod |
| Enter | Start, and go on after a game |
| G | Score, how many in a row, and the speed |
| M | Misses |
| P | What is falling and where, the ring, and your gate |
| Backspace | The last message again |
| Escape | Stop the game and open the game menu |
| F1 | What to do now. Press it again for the full help page. |

S is always a track here, never the score. The question keys change nothing,
but the game goes on while you listen. To take your time, press Escape first.

## Rules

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

## Levels

| Level | Seconds for a row | At the fastest | At the same time | Ring |
|---|---|---|---|---|
| Easy | 0.55 | 0.38 | 1 | Turns only at the ends |
| Standard | 0.45 | 0.27 | 2 | Turns only at the ends |
| Hard | 0.36 | 0.20 | 3 | May turn around anywhere |

A pod takes 1.4 times as long for each row, and there is only one at a time.
Two things never reach the bottom at the same moment, on any level.

## Practice

Practice is slow, does not count misses against you, and ends after 12 things:
the relay and the sorter with one, two or four tracks, and docking with a ring
that rests or moves.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Gravity`.

- Sounds for blind players: on or off. When off, a game has only the arcade
  sounds and no speech.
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

- `game.py`: the rules, with no sound, picture or keys
- `LICENSE`: the MIT license
- `engine.py`: the steady clock under the rules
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

This is a new game in the style of the late 1970s. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
