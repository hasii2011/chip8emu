
from typing import Dict

from logging import Logger

from configparser import ConfigParser

from codeallybasic.DynamicConfiguration import DynamicConfiguration

from chip8emu.keyboard.KeyProfile import KeyProfile
from chip8emu.keyboard.Chip8KeyPadKeys import Chip8KeyPadKeys


class Chip8Configuration(DynamicConfiguration):
    cyclesPerTick: int
    activeKeyProfile: KeyProfile
    _logger: Logger
    _configParser: ConfigParser

    def __init__(self): ...

    def getActiveKeyOverrides(self) -> Dict[int, Chip8KeyPadKeys]: ...
