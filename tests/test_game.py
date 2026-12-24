"""The rules of the three games, without sound or picture."""
import pytest

from game import (BINS, BUMP, COMBO_EVERY, DOCK, DOCKED, FASTER_EVERY, GOOD,
                  JUST_GONE, LEVELS, LOCKED, MODES, ORB, OVER, PAUSE, PERFECT,
                  PLAY, POD, READY, RELAY, ROUND, SORT, SQUARE, TOP,
                  WELL_DOCKED, Game, Rules, Thing)


def begin(mode=SORT, level="standard", seed=1, late=0.0, **more):
    game = Game(Rules(mode, level, **more), seed, late)
    game.go_on()
    game.take_events()
    game.next = 10 ** 9                  # only what the test puts there
    return game


def put(game, kind, track, off=0, row=45):
    """Something that is off ticks from its beat at the bottom."""
    thing = Thing(kind, track, row, age=TOP * row + off)
    game.things.append(thing)
    return thing


def kinds(game):
    return [event[0] for event in game.take_events()]


def run(game, ticks):
    for _ in range(ticks):
        game.ticks += 1
        game.tick()


# ---- falling -------------------------------------------------------------
def test_nothing_moves_before_the_start():
    game = Game()
    game.update(5)
    game.select(1)
    game.side(1)
    assert game.state == READY and not game.things and not game.take_events()


def test_things_fall_on_the_beat():
    game = Game(Rules(misses=0), 1)
    game.go_on()
    rows = []
    while not any(e[0] == "miss" for e in game.events):
        game.update(0.01)
        rows += [(game.ticks, e) for e in game.events if e[0] == "row"
                 and (game.ticks, e) not in rows]
        if len(rows) > 7:
            break
        game.events.clear()
    first = [(t, e) for t, e in rows if e[1] == rows[0][1][1]
             and e[2] == rows[0][1][2]]
    assert first[0][0] == PAUSE and first[0][1][3] == TOP
    assert first[1][0] - first[0][0] == 45 and first[1][1][3] == TOP - 1


def test_height_goes_down_and_an_orb_goes_up_first():
    thing = Thing(ORB, 1, 40, 5, -60, 60, 0)
    heights = []
    for _ in range(60 + 5 * 40):
        heights.append(thing.height)
        thing.age += 1
    up, down = heights[:60], heights[60:]
    assert up == sorted(up) and up[0] == 0
    assert down == sorted(down, reverse=True) and max(heights) == 5


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("frame", [0.004, 0.0167, 0.25])
def test_the_frame_rate_does_not_matter(mode, frame):
    game, even = Game(Rules(mode, misses=0), 5), Game(
        Rules(mode, misses=0), 5)
    game.go_on()
    even.go_on()
    for _ in range(round(30 / frame)):
        game.update(frame)
    while even.ticks < game.ticks:
        even.update(0.01)
    assert game.take_events() == even.take_events()
    assert game.misses == even.misses > 3


# ---- the window ----------------------------------------------------------
@pytest.mark.parametrize("off, answer, points", [
    (-46, "early", 0), (-45, "hit", GOOD), (-16, "hit", GOOD),
    (-15, "hit", PERFECT), (0, "hit", PERFECT), (15, "hit", PERFECT),
    (16, "hit", GOOD), (44, "hit", GOOD)])
@pytest.mark.parametrize("mode", [SORT, RELAY])
def test_the_edges_of_the_window(mode, off, answer, points):
    game = begin(mode)
    put(game, ROUND if mode == SORT else ORB, 2, off)
    game.select(2)
    if mode == SORT:
        game.side(-1)
    assert answer in kinds(game) and game.score == points


def test_it_falls_through_when_the_window_ends():
    game = begin()
    put(game, ROUND, 0, 43)
    run(game, 1)
    assert game.things
    run(game, 1)
    assert not game.things and game.misses == 1
    assert ("miss", "fell", 0, 1) in game.take_events()


def test_timing_is_told():
    for off, told in ((-30, -1), (3, 0), (30, 1)):
        game = begin(RELAY)
        put(game, ORB, 1, off)
        game.select(1)
        assert [e[2] for e in game.take_events() if e[0] == "hit"] == [told]


def test_slow_headphones_move_the_window():
    game = begin(RELAY, late=0.2)
    put(game, ORB, 1, 20)
    game.select(1)
    assert game.perfects == 1
    game = begin(RELAY, late=0.2)
    put(game, ORB, 1, 60)                # would be gone without the delay
    run(game, 1)
    game.select(1)
    assert game.hits == 1


def test_early_locks_the_track():
    game = begin(RELAY)
    put(game, ORB, 1, -50)
    game.select(1)
    assert kinds(game) == ["early"] and game.combo == 0
    run(game, 10)                        # now it would be good
    game.select(1)
    assert "locked" in kinds(game) and game.hits == 0
    run(game, LOCKED - 10)
    game.select(1)
    assert game.hits == 1 and game.misses == 0


def test_late_and_empty():
    game = begin(RELAY)
    put(game, ORB, 1, 44)
    run(game, 1)
    game.take_events()
    game.select(1)
    assert kinds(game) == ["late"]
    run(game, JUST_GONE + 1)
    game.select(1)
    assert kinds(game) == ["empty"]
    game.select(1)
    assert game.misses == 1              # only the fall counts


# ---- the sorter ----------------------------------------------------------
@pytest.mark.parametrize("kind", [ROUND, SQUARE])
@pytest.mark.parametrize("way", [-1, 1])
def test_bins(kind, way):
    game = begin()
    put(game, kind, 3)
    game.select(3)
    game.side(way)
    good = BINS[kind] == way
    assert (game.hits, game.misses) == ((1, 0) if good else (0, 1))
    assert not game.things


def test_only_the_chosen_gate_moves():
    game = begin()
    put(game, ROUND, 3)
    game.select(1)
    game.side(-1)
    assert game.things and kinds(game)[-1] == "empty"


def test_the_lowest_cell_of_a_track_goes_first():
    game = begin(level="hard")
    low, high = put(game, ROUND, 1, 5), put(game, SQUARE, 1, -30)
    game.select(1)
    game.side(-1)
    assert game.things == [high] and low not in game.things
    assert game.hits == 1


# ---- the relay -----------------------------------------------------------
def test_an_orb_goes_up_again():
    game = begin(RELAY, "easy")
    put(game, ORB, 2)
    game.select(2)
    (orb,) = game.things
    assert orb.age < 0 and orb.track == 2        # easy: the same track
    game.select(2)
    assert game.hits == 1                # it cannot be caught going up
    run(game, orb.rise)
    assert orb.height == orb.top


def test_orbs_go_as_far_aside_as_the_level_lets_them():
    for level, most in (("easy", 0), ("standard", 1), ("hard", 3)):
        far = set()
        for seed in range(60):
            game = begin(RELAY, level, seed)
            put(game, ORB, 0)
            game.select(0)
            far.add(game.things[0].track)
        assert max(far) == most


def play_all(rules, seed, seconds, late=0):
    """Somebody who hears the beats and presses on them."""
    game = Game(rules, seed)
    game.go_on()
    beats, plan = [], []
    while game.ticks < seconds * 100 and game.state == PLAY:
        game.update(0.01)
        for event in game.take_events():
            if event[0] == "row" and event[3] == 0:
                beats.append(game.ticks)
                plan.append((game.ticks + late, event[1], event[2]))
        for when, track, kind in [p for p in plan if p[0] <= game.ticks]:
            plan.remove((when, track, kind))
            if rules.mode == DOCK:
                continue
            game.select(track)
            if rules.mode == SORT:
                game.side(BINS[kind])
        if rules.mode == DOCK and game.things:
            pod = game.things[0]
            if pod.track != game.ring:
                game.side(1 if game.ring > pod.track else -1)
            elif abs(pod.off()) < 5:
                game.release()
    return game, beats


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("level", LEVELS)
def test_a_good_player_never_misses(mode, level):
    for seed in range(4):
        game, beats = play_all(Rules(mode, level), seed,
                               400 if mode == DOCK else 180)
        assert game.misses == 0 and game.state == PLAY
        assert game.row_ticks == LEVELS[level].fastest
        assert game.hits > 25 and (beats or mode == DOCK)


@pytest.mark.parametrize("mode", [SORT, RELAY])
@pytest.mark.parametrize("level", LEVELS)
def test_two_things_never_need_a_key_at_once(mode, level):
    """Also at full speed, and also if the player is a little slow."""
    for seed in range(6):
        game, beats = play_all(Rules(mode, level), seed, 200, late=8)
        gaps = [b - a for a, b in zip(beats, beats[1:])]
        assert min(gaps) >= LEVELS[level].gap * LEVELS[level].fastest - 1
        if level == "easy":
            assert min(gaps) >= 100
    assert game.misses == 0


def test_there_are_never_too_many_at_once():
    for mode, level in ((SORT, "easy"), (SORT, "hard"), (RELAY, "easy"),
                        (RELAY, "standard"), (RELAY, "hard")):
        game = Game(Rules(mode, level, 0), 3)
        game.go_on()
        most = 0
        for _ in range(12000):
            game.update(0.01)
            most = max(most, len(game.things))
            for thing in list(game.things):
                if thing.off() == 0:
                    game.select(thing.track)
                    if mode == SORT:
                        game.side(BINS[thing.kind])
        assert most == LEVELS[level].live


# ---- docking -------------------------------------------------------------
def dock(ring=2, track=2, off=0, **more):
    game = begin(DOCK, ring_rests=True, **more)
    game.ring = game.ring_before = ring
    put(game, POD, track, off, 63)
    return game


def test_docking():
    game = dock()
    game.release()
    assert game.score == WELL_DOCKED and not game.things
    game = dock(off=-40)
    game.release()
    assert game.score == DOCKED


def test_a_bump_costs_points_but_not_the_pod():
    game = dock(track=1)
    game.release()
    assert game.bumps == 1 and game.things and game.misses == 0
    game.side(1)
    game.release()                       # still locked
    assert game.hits == 0
    game.things[0].age -= LOCKED
    run(game, LOCKED)
    game.release()
    assert game.score == WELL_DOCKED - BUMP


def test_the_pod_moves_and_stops_at_the_edge():
    game = dock(track=2, off=-200)
    game.side(1)
    assert game.things[0].track == 3
    game.take_events()
    game.side(1)
    assert game.things[0].track == 3 and kinds(game) == ["edge"]
    game.select(0)
    assert game.things[0].track == 0


def test_aligned_is_told_once():
    game = dock(ring=2, track=1, off=-200)
    game.side(1)
    assert kinds(game) == ["steered", "aligned"]
    run(game, 20)
    assert "aligned" not in kinds(game)


def test_the_ring_goes_to_and_fro():
    game = begin(DOCK)
    places = []
    while len(places) < 12:
        run(game, 1)
        places += [e[1:] for e in game.take_events() if e[0] == "ring"]
    assert all(abs(a - b) == 1 for a, b in places)
    assert [b for _, b in places] == [2, 1, 0, 1, 2, 3, 2, 1, 0, 1, 2, 3]


def test_a_lost_pod():
    game = dock(off=61)
    run(game, 2)
    assert game.misses == 1 and not game.things
    assert game.next >= game.ticks + PAUSE - 1


def test_the_ring_is_heard_late_too():
    game = dock(ring=2, track=1, late=0.2)
    game.ring_before, game.ring_age = 1, 5       # it has just gone to 2
    game.release()
    assert game.hits == 1


# ---- points, speed and the end -------------------------------------------
def test_combos():
    game = begin(RELAY, "easy")
    for _ in range(COMBO_EVERY * 2):
        game.things.clear()
        put(game, ORB, 0)
        game.select(0)
    assert game.score == 10 * PERFECT + 10 + 20
    game.miss("fell", 0)
    assert game.combo == 0 and game.best_combo == 10


def test_it_gets_faster_down_to_a_limit():
    for level, numbers in LEVELS.items():
        game = begin(RELAY, level)
        speeds = []
        for hits in range(0, 400, FASTER_EVERY):
            game.hits = hits
            speeds.append(game.row_ticks)
        assert speeds[0] == numbers.row and speeds[-1] == numbers.fastest
        assert speeds == sorted(speeds, reverse=True)


@pytest.mark.parametrize("limit", [3, 5])
def test_the_misses_end_the_game(limit):
    game = Game(Rules(misses=limit), 1)
    game.go_on()
    game.update(120)
    assert game.state == OVER and game.misses == limit
    assert [e[0] for e in game.take_events()][-1] == "game over"
    game.update(5)
    game.select(1)
    game.side(1)
    game.release()
    assert not game.take_events()


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("tracks", [(0,), (0, 3), (0, 1, 2, 3)])
def test_practice(mode, tracks):
    if mode == DOCK:
        tracks = (0, 1, 2, 3)            # docking always uses all four
    rules = Rules(mode, "easy", 0, tracks, 12)
    game, _ = play_all(rules, 2, 300)
    assert game.state == OVER and game.hits == 12
    idle = Game(rules, 2)
    idle.go_on()
    seen = set()
    while idle.state == PLAY:
        idle.update(0.01)
        seen |= {thing.track for thing in idle.things}
    assert idle.misses == 12 and seen == set(tracks)
    assert idle.row_ticks == LEVELS["easy"].row
