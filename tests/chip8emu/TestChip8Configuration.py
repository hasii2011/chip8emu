
from typing import Optional

from pathlib import Path

from unittest import TestSuite
from unittest import defaultTestLoader
from unittest import main as unitTestMain

from codeallybasic.SingletonV3 import SingletonV3
from codeallybasic.ConfigurationLocator import ConfigurationLocator
from codeallybasic.DynamicConfiguration import UnDefinedValueDescription

from chip8emu.Chip8Configuration import Chip8Configuration

from tests.chip8emu.BaseTest import BaseTest

TEST_MODULE_NAME:             str = 'chip8emu'
TEST_PREFERENCES_FILE_NAME:   str = f'{TEST_MODULE_NAME}.ini'
TEST_DEFAULT_CYCLES_PER_TICK: int = 10


class TestChip8Configuration(BaseTest):
    """
    Unit tests for Chip8Configuration.
    """

    @classmethod
    def setUpClass(cls):
        """Initialize test class."""
        super().setUpClass()

    def setUp(self):
        """Back up any existing chip8emu.ini and clear cached singleton."""
        super().setUp()

        locator:   ConfigurationLocator = ConfigurationLocator()
        prefsPath: Path                 = locator.applicationPath(applicationName=TEST_MODULE_NAME, create=False)
        prefsFile: Path                 = prefsPath / TEST_PREFERENCES_FILE_NAME

        self._createdPrefsDir: bool = prefsPath.exists() is False

        if prefsFile.exists() is True:
            self._savePath: Optional[Path] = prefsFile.rename(f'{prefsFile}.SAVE')
        else:
            self._savePath = None

        self._prefsFile: Path = prefsFile
        SingletonV3._instances.pop(Chip8Configuration, None)

    def tearDown(self):
        """Restore original chip8emu.ini or remove the file created by the test."""
        super().tearDown()

        SingletonV3._instances.pop(Chip8Configuration, None)
        if self._savePath is not None:
            self._prefsFile.unlink(missing_ok=True)
            self._savePath.rename(str(self._prefsFile))
        else:
            self._prefsFile.unlink(missing_ok=True)
            if self._createdPrefsDir is True and self._prefsFile.parent.exists() is True:
                if any(self._prefsFile.parent.iterdir()) is False:
                    self._prefsFile.parent.rmdir()

    def testDefaultInstantiation(self):
        """Verify Chip8Configuration instantiates and creates chip8emu.ini."""
        config: Chip8Configuration = Chip8Configuration()

        self.assertIsNotNone(config)
        self.assertTrue(self._prefsFile.exists())

    def testDefaultCyclesPerTick(self):
        """Verify cyclesPerTick defaults to 10 as an int."""
        config:        Chip8Configuration = Chip8Configuration()
        cyclesPerTick: int                = config.cyclesPerTick

        self.assertIsInstance(cyclesPerTick, int)
        self.assertEqual(TEST_DEFAULT_CYCLES_PER_TICK, cyclesPerTick)

    def testPreservesCamelCaseKey(self):
        """Verify optionxform preserves camelCase cyclesPerTick in chip8emu.ini."""
        Chip8Configuration()
        iniContents: str = self._prefsFile.read_text()

        self.assertIn('[Emulator]', iniContents)
        self.assertIn('cyclesPerTick = 10', iniContents)

    def testModifyCyclesPerTick(self):
        """Verify updating cyclesPerTick writes through and reloads accurately."""
        config:    Chip8Configuration = Chip8Configuration()
        saveValue: int                = config.cyclesPerTick
        newValue:  int                = 15

        config.cyclesPerTick = newValue
        self.assertEqual(newValue, config.cyclesPerTick)

        SingletonV3._instances.pop(Chip8Configuration, None)
        reloadedConfig: Chip8Configuration = Chip8Configuration()
        self.assertEqual(newValue, reloadedConfig.cyclesPerTick)

        reloadedConfig.cyclesPerTick = saveValue

    def testNoValueDescription(self):
        """Verify setting an undeclared key raises UnDefinedValueDescription."""
        config: Chip8Configuration = Chip8Configuration()

        self.assertRaises(UnDefinedValueDescription, lambda: self._setBadValue(config))

    def _setBadValue(self, config: Chip8Configuration):
        config.bogusKey = 'I am bogus'  # type: ignore


def suite() -> TestSuite:
    testSuite: TestSuite = TestSuite()
    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8Configuration))
    return testSuite


if __name__ == '__main__':
    unitTestMain()
