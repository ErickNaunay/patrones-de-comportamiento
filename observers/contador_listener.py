from domain.interfaces import ObservadorClick

class ContadorListener(ObservadorClick):
    def __init__(self):
        self.count = 0

    def on_click(self, nombre: str) -> None:
        self.count += 1
        print(f'Counter {nombre}: {self.count} times clicked!')
