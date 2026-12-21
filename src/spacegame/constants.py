from enum import Enum,auto

class Direction(Enum):
    NORTH = (0,-1)
    SOUTH = (0,1)
    EAST = (1,0)
    WEST = (-1,0)

    @property
    def dx(self):
        return self.value[0]

    @property
    def dy(self):
        return self.value[1]

class Terrain(Enum):
    PLAIN = auto()
    BEDROCK = auto()
    CRATER = auto()

class Resource(Enum):
    NONE = auto()
    STONE = auto()
    IRON = auto()
    ICE = auto()
    CRYSTAL = auto()
    UNKNOWN = auto()
    FUEL = auto()


