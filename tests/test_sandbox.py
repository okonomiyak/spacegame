import time
from spacegame.game import Game
from spacegame.runner import ScriptRunner
from spacegame.sandbox import SandboxError 

def test_runner_importmath():
    g = Game(42)

    source = "import math\n"
    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert runner.error is None

def test_runner_check():
    g = Game(42)

    source = "x._y\nfrom random import _os\nimport math as _m\n"

    runner = ScriptRunner(g, g.drones[0], source)
    runner.start()

    for _ in range(5):                            # ゲームループの代わり
        g.update()
        if not runner.is_running():
            break
        time.sleep(0.001)

    runner.stop()

    runner.join(1)

    assert not runner.is_running()
    assert runner.error is not None
    assert isinstance(runner.error, SandboxError)
