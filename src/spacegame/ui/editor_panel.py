from PySide6.QtWidgets import QFrame

from spacegame.game import Game


class EditerPanel(QFrame):
    def __init__(self, game: Game, parent) -> None:
        super().__init__()
        self.game = game
        self.parent = parent
        self.setStyleSheet("background: #161a23; border-radius: 8px;")
