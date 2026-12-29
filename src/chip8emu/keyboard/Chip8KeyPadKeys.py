
from typing import Dict
from typing import Optional

from enum import Enum

from pygame import K_1
from pygame import K_2
from pygame import K_3
from pygame import K_4
from pygame import K_q
from pygame import K_w
from pygame import K_e
from pygame import K_r
from pygame import K_a
from pygame import K_s
from pygame import K_d
from pygame import K_f
from pygame import K_z
from pygame import K_x
from pygame import K_c
from pygame import K_v
from pygame import K_UP
from pygame import K_DOWN
from pygame import K_LEFT
from pygame import K_RIGHT
from pygame import K_SPACE


class Chip8KeyPadKeys(Enum):

    Zero        = 0x0
    One         = 0x1
    Two         = 0x2
    Three       = 0x3
    Four        = 0x4
    Five        = 0x5
    Six         = 0x6
    Seven       = 0x7
    Eight       = 0x8
    Nine        = 0x9
    A           = 0xA
    B           = 0xB
    C           = 0xC
    D           = 0xD
    E           = 0xE
    F           = 0xF
    UNSUPPORTED = 0xDEADBEEF

    @staticmethod
    def toEnum(key: int, keyMap: Optional[Dict[int, 'Chip8KeyPadKeys']] = None) -> 'Chip8KeyPadKeys':
        """
        Convert a pygame key code to the matching CHIP-8 keypad enum value.

        Args:
            key:    The pygame keyboard value.
            keyMap: Optional active key mapping overriding DEFAULT_KEY_MAP.

        Returns:
            The matching Chip8KeyPadKeys member, or Chip8KeyPadKeys.UNSUPPORTED.
        """
        if keyMap is None:
            activeKeyMap: Dict[int, Chip8KeyPadKeys] = DEFAULT_KEY_MAP
        else:
            activeKeyMap = keyMap

        return activeKeyMap.get(key, Chip8KeyPadKeys.UNSUPPORTED)


# Positional 4x4 COSMAC VIP layout mapped to the left side of a QWERTY keyboard:
#   1 2 3 C  ->  1 2 3 4
#   4 5 6 D  ->  Q W E R
#   7 8 9 E  ->  A S D F
#   A 0 B F  ->  Z X C V
DEFAULT_KEY_MAP: Dict[int, Chip8KeyPadKeys] = {
    K_1: Chip8KeyPadKeys.One,
    K_2: Chip8KeyPadKeys.Two,
    K_3: Chip8KeyPadKeys.Three,
    K_4: Chip8KeyPadKeys.C,
    K_q: Chip8KeyPadKeys.Four,
    K_w: Chip8KeyPadKeys.Five,
    K_e: Chip8KeyPadKeys.Six,
    K_r: Chip8KeyPadKeys.D,
    K_a: Chip8KeyPadKeys.Seven,
    K_s: Chip8KeyPadKeys.Eight,
    K_d: Chip8KeyPadKeys.Nine,
    K_f: Chip8KeyPadKeys.E,
    K_z: Chip8KeyPadKeys.A,
    K_x: Chip8KeyPadKeys.Zero,
    K_c: Chip8KeyPadKeys.B,
    K_v: Chip8KeyPadKeys.F,
}

OVERRIDE_KEY_MAP: Dict[str, int] = {
    'UP':    K_UP,
    'DOWN':  K_DOWN,
    'LEFT':  K_LEFT,
    'RIGHT': K_RIGHT,
    'SPACE': K_SPACE,
}
