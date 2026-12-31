"""Keys, sounds and words of LED Gravity."""
import itertools

import numpy as np
import pygame
import pytest
from helpers import heard, make_app, run_for

import main
import sounds
from game import (DOCK, MODES, ORB, OVER, PLAY, POD, RELAY, ROUND, SORT, TOP,
                  Rules, Thing)

KEYS = (pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def begin(app, mode, level="standard", record="", **more):
    app.start(Rules(mode, level, **more), "", record, 1)
    press(app, pygame.K_RETURN)
    app.game.next = 10 ** 9
    app.game.things.clear()


def put(app, kind, track, off=0):
    thing = Thing(kind, track, 45, age=TOP * 45 + off)
    app.game.things.append(thing)
    return thing


def test_the_beats_are_heard_on_their_track(app):
    begin(app, SORT)
    put(app, ROUND, 2, -TOP * 45)
    run_for(app, 3.3)
    beats = heard(app, "lane")
    assert [b[4] for b in beats] == [6, 5, 4, 3, 2, 1, 0]
    assert {b[0] for b in beats} == {"track2"} and beats[0][3] == ROUND


def test_two_things_have_two_channels(app):
    begin(app, SORT)
    put(app, ROUND, 0, -100)
    put(app, "square", 3, -90)
    run_for(app, 0.6)
    assert {b[0] for b in heard(app, "lane")} == {"track0", "track3"}


def test_nothing_is_spoken_while_things_fall(app):
    begin(app, SORT)
    count = len(app.spoken)
    put(app, ROUND, 1)
    press(app, pygame.K_s, pygame.K_LEFT)
    put(app, ROUND, 1)
    press(app, pygame.K_RIGHT)
    run_for(app, 2)
    assert len(app.spoken) == count
    assert app.message == "The wrong bin. 1 of 5."


def test_s_is_a_track_and_never_a_question(app):
    begin(app, RELAY)
    put(app, ORB, 1)
    count = len(app.spoken)
    press(app, pygame.K_s)
    assert app.game.hits == 1 and len(app.spoken) == count
    assert heard(app, "hit") == [("arcade", "hit", 1, 0)]
    assert heard(app, "rise")


def test_questions(app):
    begin(app, SORT)
    put(app, ROUND, 2, -90)
    before = app.game.score, app.game.misses, len(app.game.things)
    press(app, pygame.K_g)
    assert app.spoken[-1] == "0 points. 0 in a row. Speed 1. 0 of 5 misses."
    press(app, pygame.K_m)
    assert app.spoken[-1] == "0 of 5 misses."
    for key in (pygame.K_w, pygame.K_p):
        press(app, key)
        assert app.spoken[-1] == "Round on D, row 2. Your gate is A."
    assert before == (app.game.score, app.game.misses, len(app.game.things))


def test_docking_by_keys(app):
    begin(app, DOCK, ring_rests=True)
    app.game.ring = 2
    put(app, POD, 1)
    press(app, pygame.K_w)
    assert app.spoken[-1] == "Pod on S, row 0. Ring on D."
    press(app, pygame.K_SPACE)
    assert heard(app, "bump")
    app.game.locked = [0] * 4
    press(app, pygame.K_RIGHT)
    assert heard(app, "aligned")
    press(app, pygame.K_SPACE)
    assert heard(app, "docked") == [("arcade", "docked", 2, 0)]


def test_the_ring_tells_its_way(app):
    begin(app, DOCK)
    run_for(app, 6)
    ways = [(r[2], r[3]) for r in heard(app, "ring")]
    assert ways[:4] == [(3, 2), (2, 1), (1, 0), (0, 1)]


def test_a_game_ends_and_keeps_the_record(app):
    begin(app, RELAY, record="Bounce relay standard")
    put(app, ORB, 0)
    press(app, pygame.K_a)
    app.game.next = 0
    run_for(app, 60)
    assert app.game.state == OVER
    assert "A new high score!" in app.spoken[-1]
    assert app.records["Bounce relay standard"] == 15
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_every_game_and_practice_starts(app):
    surface = pygame.Surface((1200, 900))
    for name in [*MODES, *app.pages[main.DRILLS][:8]]:
        app.actions()[name]()
        app.draw_board(surface)
        press(app, pygame.K_RETURN)
        run_for(app, 4)
        app.draw_board(surface)
        press(app, *KEYS, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_SPACE)
        app.draw_board(surface)
        assert app.game.state == PLAY, name


def test_practice_uses_only_its_tracks(app):
    app.actions()["Relay, two tracks"]()
    press(app, pygame.K_RETURN, pygame.K_s)
    assert app.played[-1] == ("keys", "edge")
    assert app.game.rules.tracks == (0, 3) and app.game.rules.misses == 0


def test_the_sound_delay_reaches_the_rules(app):
    app.chosen["Sound delay"] = "200"
    app.start(Rules(RELAY))
    press(app, pygame.K_RETURN)
    assert app.game.late == 20


def pitch(wave):
    wave = np.asarray(wave)
    power = np.abs(np.fft.rfft(wave, 1 << 16))
    return np.argmax(power) * 44100 / (1 << 16)


def test_tracks_differ_without_stereo():
    """No track is ever heard as another one, wherever a thing is."""
    for kind in ("round", "square", "orb", "pod"):
        ranges = []
        for track in range(4):
            notes = [pitch(sounds.lane(track, kind, row, 45))
                     for row in (7, 4, 2, 1)]
            assert notes == sorted(notes, reverse=True)      # going down
            ranges.append((min(notes), max(notes)))
        for (_, high), (low, _) in itertools.pairwise(ranges):
            assert low > high * 1.2, kind


def test_mono_and_stereo_play_the_same_game(app):
    logs = []
    for speakers in ("stereo", "mono"):
        app.chosen["Speakers"] = speakers
        app.played.clear()
        app.start(Rules(SORT), seed=4)
        press(app, pygame.K_RETURN)
        run_for(app, 12)
        logs.append(list(app.played))
    assert logs[0] == logs[1] and len(logs[0]) > 15


def test_help_says_the_right_numbers():
    text = " ".join(main.HELP)
    assert "Five misses" in text and "every 8 catches" in text
