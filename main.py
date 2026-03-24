"""
Tenemos un Boton (Publisher)

Cuando se de click al boton, notifique a varios servicios:
- Sonido
- Contador de clicks
- Logger 
"""

from domain.boton import Boton
from observers.confeti_listener import ConfetiListener
from observers.contador_listener import ContadorListener
from observers.logger_listener import LoggerListener
from observers.sonido_listener import SonidorListener

def main():
    
    boton = Boton('Signup')

    # Crear Observadores
    sonido_listener = SonidorListener()
    logger_listener = LoggerListener()
    contador_listener = ContadorListener()
    confeti_listener = ConfetiListener()

    # Subscribir observadores al boton (publisher)
    boton.subscribe(sonido_listener)
    boton.subscribe(logger_listener)
    boton.subscribe(contador_listener)
    boton.subscribe(confeti_listener)

    # Disparamos el evento
    boton.click()

    # Unsubcriber Observadores: Sonido y Logger
    boton.unsubscribe(sonido_listener)
    boton.unsubscribe(logger_listener)

    # Disparamos el evento
    boton.click()

if __name__ == "__main__":
    main()
    