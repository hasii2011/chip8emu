
from logging import config
from logging import Logger
from logging import getLogger

from json import load as jsonLoad

from pygame import Surface
from pygame import init as pyGameInit
from pygame import image as pyGameImage
from pygame import display as pyGameDisplay

from codeallybasic.ResourceManager import ResourceManager

from albow.themes.ThemeLoader import ThemeLoader
from albow.themes.Theme import Theme

from chip8emu.ui.Chip8UIShell import Chip8UIShell

from chip8emu.ui.Chip8Screen import Chip8Screen

JSON_LOGGING_CONFIG_FILENAME = 'loggingConfiguration.json'
LOGGING_RESOURCE_PATH        = 'chip8emu/resources'
LOGGING_PACKAGE_NAME         = 'chip8emu.resources'
APP_ICON_RELATIVE_PATH       = 'icons/sourceimages/chip8emu-logo.png'
MADE_UP_PRETTY_MAIN_NAME     = 'Chip8Main'

MENU_BAR_HEIGHT_ADJUSTMENT:          int = 24
INTERNALS_DISPLAY_HEIGHT_ADJUSTMENT: int = 285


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
    iconPath: str = ResourceManager.retrieveResourcePath(
        bareFileName=APP_ICON_RELATIVE_PATH,
        resourcePath=LOGGING_RESOURCE_PATH,
        packageName=LOGGING_PACKAGE_NAME,
    )
    iconSurface: Surface = pyGameImage.load(iconPath)
    pyGameDisplay.set_icon(iconSurface)
    pyGameDisplay.set_caption('Python Chip 8 Emulator')

    surface: Surface = pyGameDisplay.set_mode(
        (Chip8Screen.WIDTH * Chip8Screen.SCALE_FACTOR, (Chip8Screen.HEIGHT * Chip8Screen.SCALE_FACTOR) + MENU_BAR_HEIGHT_ADJUSTMENT + INTERNALS_DISPLAY_HEIGHT_ADJUSTMENT)
    )
    shell:   Chip8UIShell = Chip8UIShell(theSurface=surface)

    logger.info(f'Starting {MADE_UP_PRETTY_MAIN_NAME}')

    shell.run()


if __name__ == '__main__':
    main()
