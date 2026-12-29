
from typing import Dict

from logging import Logger
from logging import getLogger

from codeallybasic.SingletonV3 import SingletonV3
from codeallybasic.SecureConversions import SecureConversions

from codeallybasic.DynamicConfiguration import KeyName
from codeallybasic.DynamicConfiguration import Sections
from codeallybasic.DynamicConfiguration import SectionName
from codeallybasic.DynamicConfiguration import ValueDescription
from codeallybasic.DynamicConfiguration import ValueDescriptions
from codeallybasic.DynamicConfiguration import DynamicConfiguration

from chip8emu.keyboard.KeyProfile import KeyProfile
from chip8emu.keyboard.Chip8KeyPadKeys import Chip8KeyPadKeys
from chip8emu.keyboard.Chip8KeyPadKeys import OVERRIDE_KEY_MAP

MODULE_NAME:             str = 'chip8emu'
PREFERENCES_FILE_NAME:   str = f'{MODULE_NAME}.ini'
DEFAULT_CYCLES_PER_TICK: str = '10'

EMULATOR_PROPERTIES: ValueDescriptions = ValueDescriptions(
    {
        KeyName('cyclesPerTick'): ValueDescription(
            defaultValue=DEFAULT_CYCLES_PER_TICK,
            deserializer=SecureConversions.secureInteger,
        ),
        KeyName('activeKeyProfile'): ValueDescription(
            defaultValue=KeyProfile.DEFAULT.value,
            enumUseValue=True,
            deserializer=KeyProfile,
        ),
    }
)

TANK_KEY_OVERRIDES: ValueDescriptions = ValueDescriptions(
    {
        KeyName('UP'):    ValueDescription(defaultValue='0x8'),
        KeyName('DOWN'):  ValueDescription(defaultValue='0x2'),
        KeyName('LEFT'):  ValueDescription(defaultValue='0x4'),
        KeyName('RIGHT'): ValueDescription(defaultValue='0x6'),
        KeyName('SPACE'): ValueDescription(defaultValue='0x5'),
    }
)

MISSILE_KEY_OVERRIDES: ValueDescriptions = ValueDescriptions(
    {
        KeyName('SPACE'): ValueDescription(defaultValue='0x8'),
    }
)

sections: Sections = Sections(
    {
        SectionName('Emulator'): EMULATOR_PROPERTIES,
        SectionName(KeyProfile.TANK.value):    TANK_KEY_OVERRIDES,
        SectionName(KeyProfile.MISSILE.value): MISSILE_KEY_OVERRIDES,
    }
)


class Chip8Configuration(DynamicConfiguration, metaclass=SingletonV3):
    """
    Dynamic configuration backed by chip8emu.ini.
    """

    def __init__(self):
        """
        Initialize emulator configuration backed by chip8emu.ini.

        Sets ``self._configParser.optionxform = str`` so ConfigParser preserves
        exact camelCase option names instead of lowercasing them with its
        default ``str.lower`` transform.
        """
        self._logger: Logger = getLogger(__name__)

        super().__init__(
            baseFileName=f'{PREFERENCES_FILE_NAME}',
            moduleName=MODULE_NAME,
            sections=sections,
        )
        self._configParser.optionxform = str  # type: ignore

    def getActiveKeyOverrides(self) -> Dict[int, Chip8KeyPadKeys]:
        """
        Load additive pygame-key overrides for the active KeyProfile section.

        Returns an empty dict when activeKeyProfile is KeyProfile.DEFAULT or
        its section is missing in chip8emu.ini. Only the single active section
        is read.
        """
        overrides:     Dict[int, Chip8KeyPadKeys] = {}
        activeProfile: KeyProfile                 = self.activeKeyProfile

        if activeProfile != KeyProfile.DEFAULT:
            profileName: str = activeProfile.value
            if self._configParser.has_section(profileName) is True:
                for optionName, rawValue in self._configParser.items(profileName):
                    normalizedName: str = optionName.upper()
                    if normalizedName in OVERRIDE_KEY_MAP:
                        pygameKey: int = OVERRIDE_KEY_MAP[normalizedName]
                        overrides[pygameKey] = Chip8KeyPadKeys(int(rawValue, 0))
                    else:
                        self._logger.warning(f'Unknown override key {optionName!r} in [{profileName}]; skipping')
            else:
                self._logger.warning(f'Configured key profile section [{profileName}] not found; using default QWERTY map')

        return overrides
