from spacegame.game import Game
from spacegame.constants import Direction
from spacegame.drone import OutOfFuelError

# def test_move_takes_ticks():
#     g = Game(42)
#     d = g.drones[0]
#     r = g.request(d, "move", Direction.EAT)
#     g.update()
#     assert d.x == 1          # 効果はすぐ反映
#     assert r.done is False   # でもまだ完了していない
#     for _ in range(9):
#         g.update()
#     assert r.done is False
#     g.update()
#     assert r.done is True
#     assert r.result is True

def test_error_does_not_crash_game():
    g = Game(42)
    d = g.drones[0]
    d.fuel = 0
    r = g.request(d, "move", Direction.EAST)
    g.update()                                   # ここで落ちなければOK
    assert r.done is True                        # すぐ完了扱い
    assert isinstance(r.error, OutOfFuelError)   # 例外が入っている
    assert d.current is None                     # ドローンは手が空いたまま

def test_event_is_set_when_done():
    g = Game(42)
    r = g.request(g.drones[0], "move", Direction.EAST)
    assert not r.event.is_set()
    for _ in range(11):
        g.update()
    assert r.event.is_set()



