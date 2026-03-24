from domain.interfaces import ObservadorClick

class LoggerListener(ObservadorClick):
    def on_click(self, nombre: str) -> None:
        print(f'Log: [button-click] en {nombre}')
