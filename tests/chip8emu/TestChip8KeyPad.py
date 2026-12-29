
from typing import Dict

from unittest import TestSuite
from unittest import defaultTestLoader

from unittest import main as unitTestMain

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
from pygame import K_SPACE

from tests.chip8emu.BaseTest import BaseTest

from chip8emu.keyboard.Chip8KeyPad import Chip8KeyPad
from chip8emu.keyboard.Chip8KeyPadKeys import Chip8KeyPadKeys
from chip8emu.keyboard.Chip8KeyPadKeys import DEFAULT_KEY_MAP


class TestChip8KeyPad(BaseTest):

    @classmethod
    def setUpClass(cls):
        """"""
        super().setUpClass()

    def setUp(self):
        """"""
        super().setUp()
        self.keypad: Chip8KeyPad = Chip8KeyPad()

    def tearDown(self):
        super().tearDown()

    def testStringRepr(self):

        self.logger.info(f'{self.keypad}')

    def testDefaultQwertyMapping(self):
        """Verify all 16 keys map to the positional 4x4 CHIP-8 QWERTY layout."""
        expectedMappings: Dict[int, Chip8KeyPadKeys] = {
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

        for pygameKey, expectedKey in expectedMappings.items():
            self.assertEqual(expectedKey, Chip8KeyPadKeys.toEnum(pygameKey))

    def testUnsupportedKeyReturnsUnsupported(self):
        """Verify unmapped keys return Chip8KeyPadKeys.UNSUPPORTED by default."""
        self.assertEqual(Chip8KeyPadKeys.UNSUPPORTED, Chip8KeyPadKeys.toEnum(K_UP))
        self.assertEqual(Chip8KeyPadKeys.UNSUPPORTED, Chip8KeyPadKeys.toEnum(K_SPACE))

    def testCustomKeyMapOverlay(self):
        """Verify an additive keyMap overrides target keys while preserving QWERTY keys."""
        activeKeyMap: Dict[int, Chip8KeyPadKeys] = dict(DEFAULT_KEY_MAP)
        activeKeyMap[K_UP] = Chip8KeyPadKeys.Eight
        activeKeyMap[K_SPACE] = Chip8KeyPadKeys.Five

        self.assertEqual(Chip8KeyPadKeys.Eight, Chip8KeyPadKeys.toEnum(key=K_UP, keyMap=activeKeyMap))
        self.assertEqual(Chip8KeyPadKeys.Five, Chip8KeyPadKeys.toEnum(key=K_SPACE, keyMap=activeKeyMap))
        self.assertEqual(Chip8KeyPadKeys.One, Chip8KeyPadKeys.toEnum(key=K_1, keyMap=activeKeyMap))


def suite() -> TestSuite:

    testSuite: TestSuite = TestSuite()

    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8KeyPad))

    return testSuite


if __name__ == '__main__':
    unitTestMain()
