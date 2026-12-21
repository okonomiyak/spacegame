from spacegame.game import Game
from spacegame.drone import Drone

def make_api(game:Game,drone:Drone):
    def move(direction):
        return _game_function(game,drone,"move",direction)
    def drill():
        return _game_function(game,drone,"drill")
    def unload():
        return _game_function(game,drone,"unload")
    def refuel():
        return _game_function(game,drone,"refuel")
    def get_fuel():
        return drone.fuel
    def get_pos_x():
        return drone.x
    def get_pos_y():
        return drone.y
    def player_print(*arrs):
        game.add_log(*arrs)

    return {
        "move":move,
        "drill":drill,
        "unload":unload,
        "refuel":refuel,
        "print":player_print,
        "get_fuel":get_fuel,
        "get_pos_x":get_pos_x,
        "get_pos_y":get_pos_y
    }

def _game_function(game:Game,drone:Drone,fn_name:str,*args):
    r = game.request(drone,fn_name,*args)

    while not r.event.wait(timeout=0.1):
        pass

    if r.error is not None:
        raise r.error
    
    return r.result
