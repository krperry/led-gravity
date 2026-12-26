"""The original Gravity, checked against its manual and a video."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
import main
import shell
from classic import (BOTTOM, COIN_COUNT, COINS, DOCKING, FALL, HIT_LINE,
                     JUGGLING, LEVEL, LIMIT, LIVE, OVER, READY, ROWS, SHOW,
                     Original, Rules)
from gamemenu import ORIGINAL, TYPE
from original import SPEED

LEFT, MIDDLE, RIGHT = range(3)


def playing(button, seed=1, **more):
    game = Original(Rules(**more), seed)
    game.press(button)
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


# ---- juggling --------------------------------------------------------------
def until(game, column, row, way="down"):
    ball = game.balls[column]
    while (ball["row"], ball["way"]) != (row, way):
        game.update(0.01)


def test_a_ball_takes_as_long_as_in_the_video():
    game = playing(LEFT)
    game.press(LEFT)
    until(game, 0, HIT_LINE)
    assert 45 - game.clock == pytest.approx(1.7, abs=0.15)


@pytest.mark.parametrize("row, top", ((HIT_LINE, 3), (7, 1), (BOTTOM, 0)))
def test_a_later_toss_goes_higher(row, top):
    game = playing(LEFT)
    game.press(LEFT)
    until(game, 0, row)
    game.press(LEFT)
    assert game.score == 2
    until(game, 0, top, "up")
    game.update(0.45)
    assert game.balls[0]["row"] == top


def test_a_press_above_the_hit_line_loses_the_ball():
    game = playing(LEFT)
    game.press(MIDDLE)
    until(game, 1, HIT_LINE - 1)
    game.press(MIDDLE)
    until(game, 1, HIT_LINE, "lost")
    game.press(MIDDLE)                   # too late to save it
    assert game.score == 1
    game.update(1.5)
    assert game.balls[1]["way"] == "rest" and "dropped" in kinds(game)
    game.press(MIDDLE)
    assert game.score == 2


def test_juggling_ends_after_45_seconds():
    game = playing(LEFT)
    game.update(44.9)
    assert game.state == LIVE
    game.update(0.2)
    assert game.state == OVER and game.digits == game.score == 0


def test_a_perfect_juggler_reaches_the_best_rating():
    """All balls at the hit line. The manual says 90 points is the best."""
    game = playing(LEFT)
    while game.state != OVER:
        for ball in game.balls:
            if ball["way"] == "rest" or (
                    ball["way"], ball["row"]) == ("down", HIT_LINE):
                game.press(ball["column"])
        game.update(0.01)
    assert 90 <= game.score <= 130


# ---- coin drop -------------------------------------------------------------
def fall(game, rows=0):
    while not game.coin["falling"]:
        game.update(0.01)
    if rows:
        game.update(rows * FALL + 0.005)


def test_points_for_a_coin():
    for rows in (0, 4, 8):
        game = playing(MIDDLE)
        fall(game, rows)
        game.press(LEFT)
        assert game.score == 9 - rows


def test_three_catches_bring_a_column_and_a_miss_takes_it():
    game = playing(MIDDLE)
    columns = []
    for _ in range(7):
        columns.append(game.columns)
        fall(game)
        game.press(game.coin["column"])
    assert columns == [1, 1, 1, 2, 2, 2, 3]
    assert game.score == 3 * 9 + 3 * 18 + 27
    fall(game, ROWS)
    assert game.columns == 2


def test_only_the_first_press_counts():
    game = playing(MIDDLE)
    game.press(LEFT)                     # before it falls
    fall(game)
    game.press(LEFT)
    assert game.score == 0
    game = playing(MIDDLE)
    fall(game)
    game.press(RIGHT)
    game.press(LEFT)
    assert game.score == 0


def test_there_are_25_coins():
    game = playing(MIDDLE)
    game.update(COIN_COUNT * 3.1)
    assert game.state == OVER and kinds(game).count("missed") == 25


# ---- docking ---------------------------------------------------------------
def test_the_craft_must_move_to_dock():
    game = playing(RIGHT)
    assert game.state == LEVEL and game.digits == 1
    game.press(LEFT)
    assert game.state == LIVE and game.digits == LIMIT
    game.press(LEFT)                     # it cannot be slower than still
    assert game.speed == 0
    game.craft = game.target
    game.press(MIDDLE)
    assert game.state == LEVEL and game.docked == 0
    clock = game.clock
    game.update(3)                       # the clock waits
    assert game.clock == clock


def dock(game):
    game.press(LEFT)
    game.update(3.2)
    game.press(RIGHT)
    while not game.lined_up:
        game.update(0.01)
    game.press(MIDDLE)


def test_a_perfect_docking_game():
    game = playing(RIGHT)
    for level in range(1, 10):
        assert game.level == level and game.state == LEVEL
        dock(game)
        assert game.state == SHOW
        seconds = game.seconds
        game.update(3.1)
    assert game.state == OVER and game.score == 910 + 5 * seconds
    assert game.score <= 995             # the manual's highest score


def test_docking_by_luck_costs_points():
    """These are the sums of the update in the manual."""
    for level, clock, points in (
            (1, 19.5, 100 - 100 + 95), (1, 18.9, 100 + 90),
            (9, 17.5, 100 - 90 + 85 + 10), (9, 16.9, 100 + 80 + 10),
            (9, 1.5, 100 + 5)):
        game = playing(RIGHT, first_level=level)
        game.press(LEFT)
        game.clock, game.speed, game.craft = clock, 1, game.target
        game.press(MIDDLE)
        assert game.score == points


def test_the_example_of_the_manual():
    game = playing(RIGHT)
    for _ in range(7):
        dock(game)
        game.update(3.1)
    game.score = 700 + 12 * 5
    game.press(LEFT)
    game.update(21)
    assert game.state == OVER and game.digits == 760


def test_each_level_is_faster():
    game, before = Original(), 9
    for game.level in range(1, 10):
        assert game.target_row < before
        before = game.target_row


def test_the_same_presses_give_the_same_game():
    for button in range(3):
        ends = []
        for step in (0.01, 0.1):
            game, dice = playing(button, 5), random.Random(5)
            for _ in range(150):
                game.press(dice.randrange(3))
                for _ in range(round(0.3 / step)):
                    game.update(step)
            ends.append((game.score, game.clock, game.target, game.craft))
        assert ends[0] == ends[1]


# ---- the app ---------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_original(seed=2)
    return app


def test_play_starts_the_original_unless_extended_is_chosen(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.key(pygame.K_RETURN)
    assert app.original and app.game.rules == Rules()
    app.leave_game()
    app.chosen[TYPE] = main.EXTENDED
    app.actions()["Play"]()
    assert app.original is None and app.HINT == main.App.HINT


def pick(app, mode):
    """Start one of the three games, as the main menu does."""
    app.leave_game()
    app.set_option(handheld.GAME, mode)
    app.play_chosen()
    assert app.game.state == READY and app.game.picked == mode


@pytest.mark.parametrize("mode", (JUGGLING, COINS, DOCKING))
def test_any_button_starts_the_chosen_game(app, mode):
    for key in (pygame.K_LEFT, pygame.K_DOWN, pygame.K_SPACE, pygame.K_RIGHT):
        pick(app, mode)
        assert app.spoken[-1].startswith(f"{mode}. ")
        for letter in "stl":
            app.key(ord(letter))
            assert app.spoken[-1].endswith(".")
        app.draw()
        app.key(key)
        assert app.game.mode == mode
        for letter in "stl":
            app.key(ord(letter))
            assert app.spoken[-1].endswith(".")
        app.key(pygame.K_LEFT)
        run_for(app, 3)
        app.draw()
        app.key(pygame.K_F1)


def test_the_options(app):
    app.chosen.update({handheld.BALLS: "1", handheld.FIRST: "4",
                       SPEED: "half speed"})
    app.start_original()
    app.key(pygame.K_LEFT)
    assert [ball["column"] for ball in app.game.balls] == [1]
    run_for(app, 2)
    assert app.game.clock == pytest.approx(44, abs=0.02)
    pick(app, DOCKING)
    app.key(pygame.K_RIGHT)
    assert app.game.level == 4 and not app.original.counts


def test_without_the_added_sounds_only_those_of_the_handheld_are_left(app):
    app.chosen[shell.INDICATORS] = "off"
    made, really = set(), app.sound
    app.sound = lambda name, *a, **k: made.add(name) or really(name, *a, **k)
    said, dice = len(app.spoken), random.Random(1)
    for mode in (JUGGLING, COINS, DOCKING):
        pick(app, mode)
        said = len(app.spoken)
        app.key(pygame.K_LEFT)
        while app.game.state != OVER:
            app.key(dice.choice((pygame.K_LEFT, pygame.K_DOWN,
                                 pygame.K_RIGHT, pygame.K_RIGHT)))
            run_for(app, 0.6, 0.05)
        assert len(app.spoken) == said
    assert made <= {"ball_note", "one_beep", "level_click", "clock_tick",
                    "buzzer"}
    assert {"ball_note", "clock_tick", "buzzer"} <= made


def listen(app, wants, seconds, delay=0.0):
    """Press what the sounds ask for, after a moment. No looking."""
    app.draw = lambda: pytest.fail("no looking")
    now, due = 0.0, []
    while app.game.state != OVER and now < seconds:
        app.played.clear()
        app.update(0.01)
        now += 0.01
        due += [(now + delay, key) for key in wants(app)]
        for when, key in due[:]:
            if when <= now:
                due.remove((when, key))
                app.key(key)


def test_a_blind_player_can_juggle(app):
    keys = (pygame.K_LEFT, pygame.K_DOWN, pygame.K_RIGHT)
    app.key(pygame.K_LEFT)
    for key in keys:
        app.key(key)

    def wants(app):
        """The ball turns at the top. The hit line comes 1.05 s later."""
        return [keys[sound[2]] for sound in heard(app, "ball_note")
                if sound[3]]
    # Every ball is tossed late, so it always goes up to the same height.
    app.game.rules = Rules()
    listen(app, wants, 50, 1.09)
    assert app.game.score >= 45


def test_a_blind_player_can_catch_coins(app):
    keys = (pygame.K_LEFT, pygame.K_DOWN, pygame.K_RIGHT)
    pick(app, COINS)
    app.key(pygame.K_DOWN)
    listen(app, lambda app: [keys[s[2]] for s in heard(app, "coin_falls")],
           90, 0.25)
    assert app.game.score >= 200


def test_a_blind_player_can_dock(app):
    pick(app, DOCKING)
    app.key(pygame.K_RIGHT)
    for _ in range(3):
        app.key(pygame.K_LEFT)
        app.key(pygame.K_RIGHT)
        level = app.game.level
        for _ in range(4000):
            app.played.clear()
            app.update(0.01)
            if heard(app, "in_line"):
                run_for(app, 0.12)
                app.key(pygame.K_DOWN)
                if app.game.state == SHOW:
                    break
                app.key(pygame.K_LEFT)
                app.key(pygame.K_RIGHT)
        run_for(app, 3.1)
        assert app.game.level == level + 1


def test_the_end_and_the_high_score(app):
    app.key(pygame.K_LEFT)
    app.game.score, app.game.clock = 61, 0.02
    run_for(app, 2)
    assert "61 points. Good dexterity. A new high score!" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_RETURN)
    assert app.records == {"original Juggling": 61}


def test_the_menu_stops_the_original(app):
    app.key(pygame.K_LEFT)
    app.key(pygame.K_ESCAPE)
    clock = app.game.clock
    run_for(app, 2)
    assert app.page == "Game menu" and app.game.clock == clock
    app.actions()[main.App.AGAIN[0]]()
    assert app.original and app.game.state == READY


def test_every_lesson_plays(app):
    app.leave_game()
    assert app.chosen[TYPE] == ORIGINAL
    app.open_page(shell.LEARN)
    for item in app.learn_items():
        app.play_item(item)
