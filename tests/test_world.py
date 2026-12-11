from spacegame import world
from spacegame.world import World

def test_same_seed_same_map():
    w1 = World(42)
    w2 = World(42)
    for x in range(-20,20):
        for y in range(-20,20):
            assert w1.get_tile(x,y) == w2.get_tile(x,y)

def test_diff_sedd_diff_map():
    w1 = World(42)
    w2 = World(20)
    diff = 0
    for x in range(-20,20):
        for y in range(-20,20):
            if w1.get_tile(x,y) != w2.get_tile(x,y): diff += 1
    assert diff > 1

def test_diff_mas():
    w1 = World(42)
    for x in range(-20,20):
        for y in range(-20,20):
            assert w1.get_tile(15,0) is not w1.get_tile(16,0)

def test_diff_chank():
    w = World(30)
    w.get_tile(0,0)
    w.get_tile(-1,0)
    assert len(w.chunks) == 2
    assert (0,0) in w.chunks
    assert (-1,0) in w.chunks

