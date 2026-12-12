import threading
import time

from spacegame.api import make_api
from spacegame.constants import Direction
from spacegame.game import Game


def test_api_move_in_thread():
    g = Game(42)
    api = make_api(g, g.drones[0])
    result = {}

    def script():                                   # プレイヤーのスクリプトの代わり
        result["move"] = api["move"](Direction.EAST)
        result["x"] = api["get_pos_x"]()

    _test_game_loop(g,script)

    assert result["move"] is True
    assert result["x"] == 1
    assert g.drones[0].x == 1
    
def test_api_fuel_in_thread():
    g = Game(42)
    api = make_api(g, g.drones[0])
    result = {}

    g.drones[0].fuel = 0
    
    def script():                                   # プレイヤーのスクリプトの代わり
        try:
            result["move"] = api["move"](Direction.EAST)
        except:
            result["error"]  = True

    _test_game_loop(g,script)

    assert result["error"] is True
    assert g.drones[0].x == 0      # 動いていない


def _test_game_loop(g:Game,script):
    t = threading.Thread(target=script)
    t.start()                                       # スクリプトを別スレッドで開始
    for _ in range(100):                            # ゲームループの代わり
        g.update()
        if not t.is_alive():
            break
    time.sleep(0.001)
    
    t.join(timeout=1)
    assert not t.is_alive()                         # スクリプトが終わっている
