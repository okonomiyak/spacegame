from os.path import join
import queue
import threading
from dataclasses import dataclass,field

from spacegame.constants import Resource

from spacegame.drone import Drone
from spacegame.world import World
from spacegame.config import CONFIG

@dataclass
class Request:
    drone:Drone
    action:str
    args:tuple = ()
    result:object = None
    done:bool = False
    error:Exception | None = None
    event:threading.Event = field(default_factory=threading.Event)

class Game:
    def __init__(self,seed) -> None:
        self.world = World(seed)
        self.drones = [Drone(1)]
        self.tick = 0
        self.queue:queue.Queue[Request] = queue.Queue()
        self.waiting: list[Request]  = []
        self.storage:dict[Resource,int] = {}
        self.log:list[str] = []
    
    def add_log(self, *arrs):
        self.log.append(" ".join(map(str,arrs)))

    def drone_at(self, x, y):
        for drone in self.drones:
            if drone.x == x and drone.y == y:
                return drone
        return None

    def request(self,drone,action,*args):
        r = Request(drone,action,args)
        self.queue.put(r)
        return r

    def update(self):
        still_waiting = []
        self.tick += 1
        
        for drone in self.drones:
            if drone.busy > 0:
                drone.busy -= 1
                if drone.busy == 0 and drone.current is not None:
                    drone.current.done = True
                    drone.current = None

        while not self.queue.empty():
            self.waiting.append(self.queue.get())

        for r in self.waiting:
            if r.drone.current is not None:
                still_waiting.append(r)
                continue

            else:
                try:
                    match r.action:
                        case "move":
                            r.result = r.drone.move(*r.args,game=self)
                        case "drill":
                            r.result = r.drone.drill(self)
                        case "unload":
                            r.result = r.drone.unload(self)
                        case "refuel":
                            r.result = r.drone.refuel(self)
                        case _:
                            raise ValueError(f"不明なアクション{r.action}")
                        
                    r.drone.busy = CONFIG["action_ticks"][r.action]
                    r.drone.current = r
                    r.drone.current.event.set()
                except Exception as e:
                    r.error = e
                    r.done = True
                    r.event.set()

            self.waiting = still_waiting

