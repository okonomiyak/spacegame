import sys
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

from spacegame.config import CONFIG
from spacegame.runner import ScriptRunner
from spacegame.game import Game
from spacegame.ui.main_window import MainWindow

def main() -> None:
    app = QApplication(sys.argv)
  
    game = Game(43)

    code ="""
for i in range(10):
    print(move(EAST))
"""
    win = MainWindow(game)

    win.show()
    runner = ScriptRunner(game,game.drones[0],code) 
    runner.start()
    QTimer.singleShot(3000, lambda: print(runner.is_running(), game.drones[0].x,game.log))

    sys.exit(app.exec())


if __name__ == "__main__":
    main()


