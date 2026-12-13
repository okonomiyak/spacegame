from dataclasses import dataclass
import random

from spacegame.config import CONFIG
from spacegame.constants import Resource, Terrain

@dataclass
class Tile():
    terrain: Terrain
    resource: Resource
    resource_amount:int

class World:
    def __init__(self,seed) -> None:
        self.seed = seed
        self.chunks = {}

    def get_tile(self,x,y):
        size = CONFIG["world"]["chunk_size"]
        c = (x // size,y // size)
        lx,ly = x % size,y % size

        if c not in self.chunks:
            self.chunks[c] = self._generate_chunk(*c)
    
        return self.chunks[c][ly][lx]

    def _generate_chunk(self,cx,cy):
        size = CONFIG["world"]["chunk_size"]
        rng = random.Random(hash((self.seed,cx,cy)))
        
        tiles = []

        for ly in range(size):
            row = []
            for lx in range(size):
                resource = Resource.STONE if rng.random() < 0.2 else Resource.NONE
                amout = 0

                if resource != Resource.NONE:
                    amout_array = CONFIG["Resources_amout"][resource.name]
                    amout = rng.randint(amout_array[0],amout_array[1])
                    
                row.append(Tile(Terrain.PLAIN,resource,amout))
            tiles.append(row)
        
        return tiles 





