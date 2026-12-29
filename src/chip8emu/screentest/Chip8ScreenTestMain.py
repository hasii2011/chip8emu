
from typing import Tuple

from logging import config
from logging import Logger
from logging import getLogger

from json import load as jsonLoad

from pygame import Surface

from pygame import init as pyGameInit
from pygame import display as pyGameDisplay

from codeallybasic.ResourceManager import ResourceManager

from albow.themes.ThemeLoader import ThemeLoader
from albow.themes.Theme import Theme

from chip8emu.screentest.Chip8ScreenTestUIShell import Chip8ScreenTestUIShell

JSON_LOGGING_CONFIG_FILENAME = 'loggingConfiguration.json'
LOGGING_RESOURCE_PATH        = 'chip8emu/resources'
LOGGING_PACKAGE_NAME         = 'chip8emu.resources'
MADE_UP_PRETTY_MAIN_NAME     = 'Chip8ScreenTestMain'

MENU_BAR_HEIGHT_ADJUSTMENT: int = 56
MENU_BAR_WIDTH_ADJUSTMENT:  int = 0


def main():
    """
    Note:
        `logging.logProcesses = False` and `logging.logThreads = False` are
        intentionally omitted. The formatters in `loggingConfiguration.json`
        do not emit process or thread IDs, so those flags only skip minor
        per-record metadata capture (negligible here). Mutating them would
        also require a module-level `import logging` rather than explicit
        single-line imports, since rebinding imported booleans only creates
        unused locals.
    """
    loggingConfigPath: str = ResourceManager.retrieveResourcePath(
        bareFileName=JSON_LOGGING_CONFIG_FILENAME,
        resourcePath=LOGGING_RESOURCE_PATH,
        packageName=LOGGING_PACKAGE_NAME,
    )
    with open(loggingConfigPath, 'r') as loggingConfigurationFile:
        configurationDictionary: dict = jsonLoad(loggingConfigurationFile)

    config.dictConfig(configurationDictionary)

    logger: Logger = getLogger(MADE_UP_PRETTY_MAIN_NAME)

    themeLoader: ThemeLoader = ThemeLoader()
    themeLoader.load()
    themeRoot: Theme = themeLoader.themeRoot
    Theme.setThemeRoot(themeRoot)

    pyGameInit()
    pyGameDisplay.set_caption('Python Chip 8 Emulator')

    windowWidthHeight: Tuple[int, int] = (720, 500)
    surface: Surface = pyGameDisplay.set_mode(windowWidthHeight)
    shell:   Chip8ScreenTestUIShell = Chip8ScreenTestUIShell(theSurface=surface)

    logger.info(f"Starting {MADE_UP_PRETTY_MAIN_NAME}")

    shell.run()


if __name__ == '__main__':
    main()
