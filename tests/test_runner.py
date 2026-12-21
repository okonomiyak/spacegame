import time

from spacegame.constants import Direction,Resource
from spacegame.game import Game
from spacegame.runner import ScriptRunner
from spacegame.world import Tile


def test_runner_move():
    g = Game(42)
    
    source = "move(East)\nmove(East)"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(100):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)
    
    runner.join(1)

    assert not runner.is_running()

    assert g.drones[0].x == 2

def test_runner_stop():
    g = Game(42)
    
    source = "while True: move(East)"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(100):                            # ゲームループの代わり
       #g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    print(runner.error)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()

def test_runner_drill():
    g = Game(42)

    tile:Tile = g.world.get_tile(0,0)
    tile.resource = Resource.STONE
    tile.resource_amount = 1
    
    source = "while True: drill()"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(100):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert tile.resource_amount == 0
    assert not runner.is_running()
    assert g.drones[0].cargo.popitem() == (Resource.STONE,1)

def test_runner_unload():
    g = Game(42)
    d = g.drones[0]
    d.cargo = {Resource.STONE:1}

    source = "unload()"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert g.storage == {Resource.STONE: 1}

def test_runner_refuel():
    g = Game(42)
    d = g.drones[0]
    fuel = 90
    g.storage = {Resource.FUEL:fuel}
    d.fuel = 0
    
    source = "refuel()"
    runner = ScriptRunner(g, d, source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert d.fuel == fuel
    assert g.storage[Resource.FUEL] == 0

def test_runner_gamefn():
    g = Game(42)
    d = g.drones[0]
    fuel = 90
    g.storage = {Resource.FUEL:fuel}

    tile:Tile = g.world.get_tile(0,0)
    tile.resource = Resource.STONE
    tile.resource_amount = 30

    source = """
drill()
drill()
move(East)
move(West)
unload()
refuel()
"""
    runner = ScriptRunner(g, d, source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(2000):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)
    
    assert not runner.is_running()
    assert runner.error is None
    assert g.storage[Resource.STONE] == 2
    assert g.storage[Resource.FUEL] == 84

def test_runner_unload():
    g = Game(42)

    source = "print()"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()
    # update() を回す(前のテストと同じ)

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert runner.error is None

def test_runner_print():
    g = Game(42)

    source = "print('hi')"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert runner.error is None
    print(g.log)
