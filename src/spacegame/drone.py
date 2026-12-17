from __future__ import annotations
import re
from typing import TYPE_CHECKING
from collections import defaultdict

from spacegame import game
from spacegame.config import CONFIG
from spacegame.constants import Direction, Resource, Terrain
from spacegame.world import Tile

if TYPE_CHECKING:
    from spacegame.game import Request,Game

class OutOfFuelError(Exception):
    pass

class Drone:
    def __init__(self,id) -> None:
        self.id = id
        self.x = 0
        self.y = 0
        self.max_fuel = CONFIG["drone"]["max_fuel"]
        self.fuel = self.max_fuel
        self.cargo:dict[Resource, int] = {}
        self.max_cargo = CONFIG["drone"]["max_cargo"]
        self.busy = 0
        self.current: Request | None = None

    def move(self, direction, game) -> bool:
        if not isinstance(direction,Direction):
            raise TypeError(f"move() には Direction を渡してください({direction!r} が渡されました)")

        cost = CONFIG["fuel_cost"]["move"]

        if self.fuel < cost:
            raise OutOfFuelError("燃料が足りません")

        nx = self.x + direction.dx
        ny = self.y + direction.dy

        tile = game.world.get_tile(nx,ny)
        if tile.terrain == Terrain.CRATER:
            return False

        if game.drone_at(nx,ny) is not None:
            return False

        self.x,self.y = nx,ny
        self.fuel -= cost
        return True
    
    def drill(self, game) -> bool:
        cost = CONFIG["fuel_cost"]["drill"]
        tmp_dict = defaultdict(int)

        if self.fuel < cost:
            raise OutOfFuelError("燃料が足りません")

        tile:Tile = game.world.get_tile(self.x,self.y)
        res = tile.resource

        if res == Resource.NONE:
            return False

        if sum(self.cargo.values()) >= self.max_cargo:
            return False

        tile.resource_amount -= 1

        self.cargo[res] = self.cargo.get(res,0) + 1

        self.fuel -= cost

        if tile.resource_amount <= 0:
            tile.resource = Resource.NONE

        return True

    def unload(self,game:Game):
        base_point = CONFIG["base"]["POINT"]
        
        if base_point[0] != self.x or base_point[1] != self.y:
            return False
        
        if sum(self.cargo.values()) <= 0:
            return False
    
        for res, amount in self.cargo.items():
            game.storage[res] = game.storage.get(res,0) + amount 
        
        self.cargo.clear()

        return True

    def refuel(self,game:Game):
        base_point = CONFIG["base"]["POINT"]
       
        if base_point[0] != self.x or base_point[1] != self.y:
            return False
        
        if self.fuel == self.max_fuel:
            return False
       
        needed = self.max_fuel - self.fuel

        tmp = min(needed,game.storage[Resource.FUEL])
        
        self.fuel += tmp
        game.storage[Resource.FUEL] -= tmp

        return True
