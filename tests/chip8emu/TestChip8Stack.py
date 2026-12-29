
from typing import List

from unittest import TestSuite
from unittest import defaultTestLoader
from unittest import main as unitTestMain

from tests.chip8emu.BaseTest import BaseTest

from chip8emu.Chip8Stack import Chip8Stack


class TestChip8Stack(BaseTest):

    @classmethod
    def setUpClass(cls):
        """"""
        super().setUpClass()

    def setUp(self):
        """"""
        super().setUp()

        self.chip8Stack:  Chip8Stack  = Chip8Stack()
        self.chip8Stack.push(0x0200)
        self.chip8Stack.push(0x0300)
        self.chip8Stack.push(0x0400)
        self.chip8Stack.push(0x0500)

    def tearDown(self):
        super().tearDown()

    def testString(self):
        self.logger.info(f'\n{self.chip8Stack.toString()}')

        stackList: List[str] = self.chip8Stack.toString().split('\n')

        self.logger.info(f'{stackList}')


def suite() -> TestSuite:

    testSuite: TestSuite = TestSuite()

    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8Stack))

    return testSuite


if __name__ == '__main__':
    unitTestMain()
