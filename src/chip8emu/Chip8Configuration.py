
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

MODULE_NAME:             str = 'chip8emu'
PREFERENCES_FILE_NAME:   str = f'{MODULE_NAME}.ini'
DEFAULT_CYCLES_PER_TICK: str = '10'

EMULATOR_PROPERTIES: ValueDescriptions = ValueDescriptions(
    {
        KeyName('cyclesPerTick'): ValueDescription(
            defaultValue=DEFAULT_CYCLES_PER_TICK,
            deserializer=SecureConversions.secureInteger,
        ),
    }
)

sections: Sections = Sections(
    {
        SectionName('Emulator'): EMULATOR_PROPERTIES,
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
