from domain.interfaces import ObservadorClick

class SonidorListener(ObservadorClick):
    def on_click(self, nombre: str) -> None:
        print(f'BEEEP!! {nombre}')