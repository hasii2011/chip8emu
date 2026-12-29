
from unittest import TestSuite
from unittest import defaultTestLoader

from unittest import main as unitTestMain

from tests.chip8emu.BaseTest import BaseTest

from chip8emu.keyboard.Chip8KeyPad import Chip8KeyPad


class TestChip8KeyPad(BaseTest):

    @classmethod
    def setUpClass(cls):
        """"""
        super().setUpClass()

    def setUp(self):
        """"""
        super().setUp()
        self.keypad:    Chip8KeyPad = Chip8KeyPad()

    def tearDown(self):
        super().tearDown()

    def testStringRepr(self):

        self.logger.info(f"{self.keypad}")


def suite() -> TestSuite:

    testSuite: TestSuite = TestSuite()

    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8KeyPad))

    return testSuite


if __name__ == '__main__':
    unitTestMain()
