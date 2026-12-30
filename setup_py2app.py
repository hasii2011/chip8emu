
from typing import Any
from typing import Dict
from typing import List
from typing import Tuple
from typing import Sequence

from sys import path

from pathlib import Path

from setuptools import setup
from setuptools.dist import Distribution

HERE: Path = Path(__file__).parent

# Add src to sys.path so chip8emu.__version__ can be read without PYTHONPATH
path.insert(0, str(HERE / 'src'))

# noinspection PyPep8
from chip8emu import __version__

EXCLUDED_DATA_NAMES: Tuple[str, ...] = ('__init__.py', 'py.typed', '.DS_Store')


class Py2AppDistribution(Distribution):
    """
    Distribution subclass that clears install_requires populated from
    pyproject.toml because py2app no longer accepts install_requires.
    """

    def __init__(self, attrs: Any = None):
        super().__init__(attrs)
        self.install_requires: List[str] = []

    def parse_config_files(self, filenames: Any = None, ignore_option_errors: bool = False):
        super().parse_config_files(filenames=filenames, ignore_option_errors=ignore_option_errors)
        self.install_requires = []


def collectDataFiles(relativeDir: str) -> List[str]:
    """
    Collect non-package data files under a source directory for py2app.
    """
    sourceDir: Path = HERE / 'src' / relativeDir
    collectedFiles: List[str] = []

    for entry in sorted(sourceDir.iterdir()):
        if entry.is_file() is False:
            continue
        if entry.name in EXCLUDED_DATA_NAMES:
            continue
        relativePath: Path = entry.relative_to(HERE)
        collectedFiles.append(str(relativePath))

    return collectedFiles


APP: List[str] = ['src/chip8emu/ui/Chip8Main.py']

DATA_FILES: List[Tuple[str, Sequence[str]]] = [
    ('chip8emu/resources', collectDataFiles('chip8emu/resources')),
    ('chip8emu/resources/icons/sourceimages', ['src/chip8emu/resources/icons/sourceimages/chip8emu-logo.png']),
    ('chip8emu/roms', collectDataFiles('chip8emu/roms')),
]

# Keep py2app options in a separate Dict[str, Any] variable so type checkers
# do not misinterpret the nested setuptools option dictionary.
# Including 'chip8emu', 'codeallybasic', 'albow', and 'pygame' ensures their
# packages and bundled assets remain unpacked on disk for importlib.resources
# and pkgutil.get_data lookups inside the .app bundle.
PY2APP_OPTIONS: Dict[str, Any] = {
    'packages': ['chip8emu', 'codeallybasic', 'albow', 'pygame'],
    'excludes': ['tkinter', '_tkinter'],
    'plist': {
        'CFBundleGetInfoString': 'An OO oriented Python Chip8 Emulator',
        'CFBundleIdentifier': 'chip8emu',
        'CFBundleShortVersionString': __version__,
        'LSEnvironment': {
            'APP_MODE': 'True',
            'PYTHONOPTIMIZE': '1',
        },
        'LSMultipleInstancesProhibited': True,
    },
}

# Intentionally omit name, version, dependencies/install_requires, packages,
# and package_dir so pyproject.toml remains the single source of truth.
setup(
    app=APP,
    data_files=DATA_FILES,
    distclass=Py2AppDistribution,
    options={'py2app': PY2APP_OPTIONS},
)
