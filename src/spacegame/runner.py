import threading
from dataclasses import field
import sys

from spacegame.constants import Direction
from spacegame.api import make_api
from spacegame.sandbox import SAFE_BUILTINS, check


class ScriptRunner:
    def __init__(self,game,drone,source) -> None:
        self.game = game
        self.drone = drone
        self.source = source
        self.error:Exception | None = None
        self.thread: threading.Thread | None = None
        self.stop_requested:bool = False

    def tracer(self,frame, event, arg):
        if self.stop_requested:
            raise ScriptStop("Stop")
        return self.tracer
    
    def start(self):
        self.thread = threading.Thread(target=self._run,daemon=True)
        self.thread.start()


    def _run(self):
        sys.settrace(self.tracer)
        env = make_api(self.game,self.drone)
        env["NORTH"] = Direction.NORTH
        env["SOUTH"] = Direction.SOUTH
        env["EAST"] = Direction.EAST
        env["WEST"] = Direction.WEST
        env["__builtins__"] = SAFE_BUILTINS

        try:
            check(self.source)
            exec(self.source,env)
        except Exception as e:
            self.error = e
        except ScriptStop as e:
            #self.errorは形がExce | Noneなので入らない
            pass
        finally:
            sys.settrace(None)

    def is_running(self):
        return self.thread is not None and self.thread.is_alive()

    def join(self,timeout_int):
        if self.thread is not None:
            self.thread.join(timeout=timeout_int)

    def stop(self):
        self.stop_requested = True

class ScriptStop(BaseException):
    pass
        
