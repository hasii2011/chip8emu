[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/hasii2011/chip8emu/graphs/commit-activity)
[![CI](https://github.com/hasii2011/chip8emu/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/hasii2011/chip8emu/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/chip8emu.svg)](https://badge.fury.io/py/chip8emu)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Copilot: No](https://img.shields.io/badge/GitHub_Copilot-No-red?logo=github&style=flat-square)](https://github.com/hasii2011/code-ally-basic/wiki/GitHub-Copilot)

Yet another CHIP-8 emulator in Python 3, using pygame through Python-albow

## Running

Run these commands from the repository root after activating the virtual environment and setting `PYTHONPATH`:

```bash
source .envrc
```

*(If `PROJECTS_BASE` is not set in your shell, activate the venv and export `PYTHONPATH` directly:)*

```bash
source pyenv-3.13.8/bin/activate
export PYTHONPATH="src:."
```

### Emulator (`Chip8Main`)

Starts the full CHIP-8 emulator UI (`src/chip8emu/ui/Chip8Main.py`):

```bash
python -m chip8emu.ui.Chip8Main
```

![CHIP-8 emulator UI](wiki-images/Chip8ScreenShot.png)

### Screen Test Harness (`Chip8ScreenTestMain`)

Starts the standalone screen test UI (`tests/screentest/Chip8ScreenTestMain.py`):

```bash
python -m tests.screentest.Chip8ScreenTestMain
```

![CHIP-8 screen test harness UI](wiki-images/ScreenTestHarness.png)

References

* https://en.wikipedia.org/wiki/CHIP-8#Virtual_machine_description
* http://devernay.free.fr/hacks/chip8/C8TECH10.HTM
