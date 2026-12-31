# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `classic.py` | rules of the original | `engine.py` |
| `original.py` | starts the original or an extended game, and what all originals share | `shell.py` |
| `handheld.py` | keys, words and sounds of the original | `classic.py`, `original.py` |
| `game.py` | rules of the extended games | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | the pictures of all kinds | `classic.py`, `game.py`, `panel.py` |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `waves.py`, `panel.py` and `shell.py` are the same, apart from
small fixes, in LED Basketball, LED Sub Chase, LED Tank Battle, LED Bowling,
LED Auto Race, LED Golf, LED Word Arcade, LED Codebreaker and LED Gravity.
Each game has its own copy, so each stands alone.

## The original and the extended games

Play starts the game chosen in the main menu, which is the original at first.
`gamemenu.py` makes that menu, and it is the same in all games that have it.
While the original is played, `App.original` is a `Handheld`. Methods of `App`
marked `or_original` pass their work to it. Menus, settings, speech and sound
are shared. `original.py` is the same in all games that have it.

The channels in `App.ALWAYS` are the sounds of the handheld. The
option Game sounds turns them off. All other channels are for blind players
and have their own option.

The rest of this page is about the extended games.

## The game's state

    ready -> play -> over

- `ready` waits without any clock.
- `play` is the only state where time passes. The game menu stops it, and a
  short count-in comes before it goes on.

`Rules` holds the kind of game and what practice changes. `LEVELS` holds the
numbers of each level.

## Things and their beat

A `Thing` has a track and an `age` in ticks of a hundredth of a second. Its
height comes from its age, so the picture, the sounds and the window can never
disagree. All times are whole ticks. A thing keeps the speed that it started
with.

- It comes to row 7 at age 0, and to each lower row after `row_ticks` more.
- The beat to press on is when it comes to row 0. `off()` gives the ticks
  since then.
- The window is `-row_ticks <= off < row_ticks`. At its end the thing is
  missed.
- Exactly on the beat is 0.35 of a row either way, but at most 0.15 seconds.
- An orb that goes up has an age below 0. It cannot be caught then.

## What happens first

In each tick, in this order:

1. Things move, the lowest first, then from left to right. Each may come to a
   new row, or be missed.
2. The ring moves, if it is time.
3. Something new comes, if there is room.

Keys act between two ticks, in the order they were pressed. A fifth miss ends
the game at once, and nothing else happens in that tick.

## Who may fall when

`clear()` looks at the time when each thing will be at the bottom. A new thing
starts only if no other one comes there within the level's gap: 2.6 rows on
standard and 2 on hard. On easy there is only one thing at a time. An orb that
would come down too close to another one goes up a little longer.

A test plays every level with somebody who only hears the beats, and checks
that nothing has to be missed, also at the highest speed.

## The ring

The ring stays for 2.2 rows on a track and then goes to the next. At the ends
it turns. On hard it may turn anywhere, by chance, at the moment it moves. The
sound and the arrow only tell the way it just went, never what it will do.

## Slow headphones

`late` is the sound delay in ticks. The window, the beat and the place of the
ring are all taken as they were that long ago.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
