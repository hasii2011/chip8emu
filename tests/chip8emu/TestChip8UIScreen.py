
from logging import getLogger

from unittest import TestSuite
from unittest import defaultTestLoader
from unittest import main as unitTestMain
from unittest.mock import MagicMock
from unittest.mock import PropertyMock

from chip8emu.ui.Chip8UIScreen import Chip8UIScreen
from chip8emu.ui.Chip8UIScreen import FALLBACK_CYCLES_PER_TICK
from chip8emu.ui.Chip8UIScreen import MIN_CYCLES_PER_TICK

from tests.chip8emu.BaseTest import BaseTest


class TestChip8UIScreen(BaseTest):
    """
    Unit tests for Chip8UIScreen timer loop behavior.
    """

    @classmethod
    def setUpClass(cls):
        """Initialize test class."""
        super().setUpClass()

    def setUp(self):
        """Initialize test fixture."""
        super().setUp()

    def tearDown(self):
        """Clean up test fixture."""
        super().tearDown()

    def testTimerEventRunsConfiguredCycles(self):
        """Verify timer_event runs cyclesPerTick CPU cycles and decrements timers once."""
        screen: Chip8UIScreen = object.__new__(Chip8UIScreen)
        mockChip8: MagicMock = MagicMock()
        mockChip8.romLoaded = True
        mockChip8.isCPUWaitingForKeyPress.return_value = False
        mockChip8.soundTimer = 1

        mockConfig: MagicMock = MagicMock()
        mockConfig.cyclesPerTick = 4

        mockEvent: MagicMock = MagicMock()
        mockEvent.dict = {'time': 16.0}

        screen.logger = getLogger(__name__)
        screen.chip8 = mockChip8
        screen.configuration = mockConfig
        screen.note = MagicMock()

        result: bool = screen.timer_event(mockEvent)

        self.assertTrue(result)
        self.assertEqual(4, mockChip8.emulateSingleCpuCycle.call_count)
        self.assertEqual(1, mockChip8.decrementDelayTimer.call_count)
        self.assertEqual(1, mockChip8.decrementSoundTimer.call_count)

    def testTimerEventStopsEarlyWhenWaitingForKeyPress(self):
        """Verify timer_event breaks out of the cycle loop when waiting for a key."""
        screen: Chip8UIScreen = object.__new__(Chip8UIScreen)
        mockChip8: MagicMock = MagicMock()
        mockChip8.romLoaded = True
        mockChip8.isCPUWaitingForKeyPress.side_effect = [False, False, True]
        mockChip8.soundTimer = 0

        mockConfig: MagicMock = MagicMock()
        mockConfig.cyclesPerTick = 10

        mockEvent: MagicMock = MagicMock()
        mockEvent.dict = {'time': 16.0}

        mockNote: MagicMock = MagicMock()
        screen.logger = getLogger(__name__)
        screen.chip8 = mockChip8
        screen.configuration = mockConfig
        screen.note = mockNote

        screen.timer_event(mockEvent)

        self.assertEqual(2, mockChip8.emulateSingleCpuCycle.call_count)
        self.assertEqual(1, mockChip8.decrementDelayTimer.call_count)
        self.assertEqual(1, mockChip8.decrementSoundTimer.call_count)
        self.assertEqual(1, mockNote.stop.call_count)

    def testTimerEventSkipsWhenRomNotLoaded(self):
        """Verify timer_event does not run cycles or decrement timers when no ROM is loaded."""
        screen: Chip8UIScreen = object.__new__(Chip8UIScreen)
        mockChip8: MagicMock = MagicMock()
        mockChip8.romLoaded = False

        mockConfig: MagicMock = MagicMock()
        mockConfig.cyclesPerTick = 10

        mockEvent: MagicMock = MagicMock()
        mockEvent.dict = {'time': 16.0}

        screen.logger = getLogger(__name__)
        screen.chip8 = mockChip8
        screen.configuration = mockConfig
        screen.note = MagicMock()

        result: bool = screen.timer_event(mockEvent)

        self.assertTrue(result)
        self.assertEqual(0, mockChip8.emulateSingleCpuCycle.call_count)
        self.assertEqual(0, mockChip8.decrementDelayTimer.call_count)
        self.assertEqual(0, mockChip8.decrementSoundTimer.call_count)

    def testTimerEventClampsNonPositiveCycles(self):
        """Verify timer_event clamps cyclesPerTick <= 0 up to MIN_CYCLES_PER_TICK."""
        screen: Chip8UIScreen = object.__new__(Chip8UIScreen)
        mockChip8: MagicMock = MagicMock()
        mockChip8.romLoaded = True
        mockChip8.isCPUWaitingForKeyPress.return_value = False
        mockChip8.soundTimer = 1

        mockConfig: MagicMock = MagicMock()
        mockConfig.cyclesPerTick = 0

        mockEvent: MagicMock = MagicMock()
        mockEvent.dict = {'time': 16.0}

        screen.logger = getLogger(__name__)
        screen.chip8 = mockChip8
        screen.configuration = mockConfig
        screen.note = MagicMock()

        screen.timer_event(mockEvent)

        self.assertEqual(MIN_CYCLES_PER_TICK, mockChip8.emulateSingleCpuCycle.call_count)

    def testTimerEventFallsBackOnInvalidCyclesValue(self):
        """Verify timer_event falls back to FALLBACK_CYCLES_PER_TICK on invalid config."""
        screen: Chip8UIScreen = object.__new__(Chip8UIScreen)
        mockChip8: MagicMock = MagicMock()
        mockChip8.romLoaded = True
        mockChip8.isCPUWaitingForKeyPress.return_value = False
        mockChip8.soundTimer = 1

        mockConfig: MagicMock = MagicMock()
        type(mockConfig).cyclesPerTick = PropertyMock(side_effect=ValueError('invalid literal'))

        mockEvent: MagicMock = MagicMock()
        mockEvent.dict = {'time': 16.0}

        screen.logger = getLogger(__name__)
        screen.chip8 = mockChip8
        screen.configuration = mockConfig
        screen.note = MagicMock()

        screen.timer_event(mockEvent)

        self.assertEqual(FALLBACK_CYCLES_PER_TICK, mockChip8.emulateSingleCpuCycle.call_count)


def suite() -> TestSuite:
    testSuite: TestSuite = TestSuite()
    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8UIScreen))
    return testSuite


if __name__ == '__main__':
    unitTestMain()
