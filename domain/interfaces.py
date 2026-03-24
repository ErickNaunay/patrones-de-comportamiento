from abc import ABC, abstractmethod

# Contrato de observacion: cualquiera clase que implemente on_click puede subscribirse
class ObservadorClick(ABC):
    @abstractmethod
    def on_click(self, nombre_boton: str) -> None:
        return NotImplementedError