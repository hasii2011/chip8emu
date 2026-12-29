
from enum import Enum


class KeyProfile(Enum):
    """
    Selects which ROM override section in chip8emu.ini is active.
    """

    DEFAULT  = 'Default'
    BLINKY   = 'Blinky'
    BLITZ    = 'Blitz'
    BRIX     = 'Brix'
    INVADERS = 'Invaders'
    MISSILE  = 'Missile'
    PONG     = 'Pong'
    TANK     = 'Tank'

    def __str__(self) -> str:
        return self.name
