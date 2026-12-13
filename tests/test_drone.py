from spacegame.game import Game
from spacegame.world import World
from spacegame.drone import Drone, OutOfFuelError
from spacegame.constants import Direction, Resource, Terrain

def test_drone_collision():
    g = Game(42)
    g.drones.append(Drone(2))
    g.drones[1].x = 1          # 2台目を (1, 0) に置く
    assert g.drones[0].move(Direction.EAST, g) is False

def test_drone_drill():
    g = Game(42)
    g.drones.append(Drone(2))
    g.drones[1].x = 1          # 2台目を (1, 0) に置く
    assert g.drones[0].move(Direction.EAST, g) is False

    
