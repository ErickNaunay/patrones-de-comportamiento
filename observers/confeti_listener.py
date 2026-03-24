from domain.interfaces import ObservadorClick

class ConfetiListener(ObservadorClick):
    def on_click(self, nombre: str) -> None:
        print('🎊🎊 You are Logged in! 🎊🎊')
