from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor
from spacegame.config import CONFIG
from spacegame.game import Game
from spacegame.constants import Resource

TILE = 32

class MapView(QWidget):
    def __init__(self, game: Game) -> None:
        super().__init__()          # 親(QWidget)の初期化。必ず最初に呼ぶ
        self.game = game
        self.colors:dict[Resource,QColor] = {Resource.NONE:QColor("#1b1f2a"),Resource.STONE:QColor("#4a5163")}
        self.cam_x,self.cam_y = CONFIG["base"]["POINT"]
 
    def paintEvent(self, event) -> None:
        tiles = [self.width() // TILE // 2,self.height() // TILE // 2]
        fx,fy = self.cam_x - tiles[0], self.cam_y - tiles[1]
 
        def _world_to_screen(wx:int, wy:int) -> tuple[int,int]:
            return ((wx - fx) * TILE, (wy - fy) * TILE)
        
        p = QPainter(self) 
        p.fillRect(self.rect (),QColor("#10131a"))

        for tx in range(fx,self.cam_x + tiles[0] + 1):
           for ty in range(fy, self.cam_y + tiles[1] + 1):
                tile = self.game.world.get_tile(tx,ty)
                c = self.colors[tile.resource]
                x,y = _world_to_screen(tx,ty)
                p.fillRect(x,y, TILE -1, TILE -1,c)


        #base
        base = CONFIG["base"]["POINT"]
        basex,basey = _world_to_screen(*base)
       
        p.setBrush(QColor("#F58220"))
        
        p.drawEllipse(basex,basey, TILE -1,TILE -1 )

        #drone
        for gd in self.game.drones:
            dronex,droney = _world_to_screen(gd.x,gd.y)
            p.setBrush(QColor("#ECC600"))
            p.drawEllipse(dronex,droney,TILE -1,TILE -1)

        
        
