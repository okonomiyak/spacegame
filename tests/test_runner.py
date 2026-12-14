import threading
import time

from spacegame.api import make_api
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
