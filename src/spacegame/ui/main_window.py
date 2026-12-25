from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

from spacegame.game import Game
from spacegame.ui.map_view import MapView


class MainWindow(QMainWindow):
    def __init__(self,game:Game) -> None:
        super().__init__()
        self.game = game
        self.setWindowTitle("spacegame")
        self.resize(1280,800)
        self.map_view = MapView(game)
        self.setCentralWidget(self.map_view)
        self.timer = QTimer()
        self.timer.timeout.connect(self._tick)
        self.timer.start(16)
    
    def _tick(self):
        self.game.update()
        self.map_view.update()
          



