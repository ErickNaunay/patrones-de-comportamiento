from typing import List
from dataclasses import dataclass
from domain.interfaces import ObservadorClick

@dataclass
class Boton:
    name: str
    _observadoresClick: List[ObservadorClick]

    def __init__(self, name: str) -> None:
        self.name = name
        self._observadoresClick = []
    
    def subscribe(self, listener: ObservadorClick) -> None:
        self._observadoresClick.append(listener)
    
    def unsubscribe(self, listener: ObservadorClick) -> None:
        if listener in self._observadoresClick:
            self._observadoresClick.remove(listener)
            return
        
        print('No existe el observador para unsubscribe')
    
    def click(self) -> None:
        for listener in self._observadoresClick:
            try:
                listener.on_click(self.name)
            except:
                print(f'Fallo la notificacion a {self.name}')