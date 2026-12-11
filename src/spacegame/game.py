from spacegame.drone import Drone
from spacegame.world import World


class Game:
    def __init__(self,seed) -> None:
        self.world = World(seed)
        self.drones = [Drone(1)]
        self.tick = 0

    def drone_at(self, x, y):
        for drone in self.drones:
            if drone.x == x and drone.y == y:
                return drone
        return None

