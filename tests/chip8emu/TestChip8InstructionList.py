
from typing import List

from unittest import TestSuite
from unittest import defaultTestLoader
from unittest import main as unitTestMain

from tests.chip8emu.BaseTest import BaseTest

from chip8emu.Chip8InstructionList import MAX_INSTRUCTIONS
from chip8emu.Chip8InstructionList import Chip8InstructionList


class TestChip8InstructionList(BaseTest):

    @classmethod
    def setUpClass(cls):
        """"""
        super().setUpClass()

    def setUp(self):
        """"""
        super().setUp()
        self.instructionList:  Chip8InstructionList  = Chip8InstructionList()

    def tearDown(self):
        super().tearDown()

    def testBasicFIFO(self):

        self.logger.info(f'testBasicFIFO - instructionList: {self.instructionList}')
        self.instructionList.add('0x300  ADD V8,0xBB')
        self.logger.info(f'testBasicFIFO - instructionList: {self.instructionList}')

        self.instructionList.add('0x302  ADDI I,V7')
        self.logger.info(f'testBasicFIFO - instructionList: {self.instructionList}')

        self.instructionList.add('0x304  CALL  0x0123')
        self.logger.info(f'testBasicFIFO - instructionList: {self.instructionList}')

        expectedValue: str = '0x300  ADD V8,0xBB'
        actualValue:   str = self.instructionList.remove()

        self.assertEqual(expectedValue, actualValue, 'Wah!  Basic FIFO is broken')

    def testExtendedFIFO(self):

        self._setupFIFO()

        expectedValue: str = '0x200  WAITKEY VC,K'
        actualValue:   str = self.instructionList.remove()

        self.assertEqual(expectedValue, actualValue, 'Wah!  Extended FIFO is broken')

    def testFIFOSize(self):

        self._setupFIFO()

        expectedValue: int = 6
        actualValue:   int = self.instructionList.size()

        self.assertEqual(expectedValue, actualValue, 'Ouch count does not match')

    def testString(self):

        self._setupFIFO()
        self.logger.info(f'\n{self.instructionList.toString()}')

        instructionList: List[str] = self.instructionList.toString().split('\n')

        self.logger.info(f'{instructionList}')

    def testMaxLenEnforced(self):

        overflowCount: int = 5
        totalItems:    int = MAX_INSTRUCTIONS + overflowCount
        expectedItems: List[str] = []

        for idx in range(totalItems):
            item: str = f'0x{0x200 + (idx * 2):03X}  INST {idx}'
            self.instructionList.add(item)
            if idx >= overflowCount:
                expectedItems.append(item)

        self.assertEqual(MAX_INSTRUCTIONS, self.instructionList.size(), 'Instruction list did not cap at maxlen')
        self.assertEqual(expectedItems, self.instructionList.items, 'Retained instructions do not match FIFO order')

    def _setupFIFO(self):

        self.instructionList.add('0x200  WAITKEY VC,K')
        self.instructionList.add('0x202  MOVM [I],V3')
        self.instructionList.add('0x204  RNDMSK V9,0x22')
        self.instructionList.add('0x206  XOR VC,V4')
        self.instructionList.add('0x208  AND VC,V4')
        self.instructionList.add('0x20A  SHL VA')

        self.logger.info(f'_setupFILO - instructionList: {self.instructionList}')


def suite() -> TestSuite:

    testSuite: TestSuite = TestSuite()

    testSuite.addTest(defaultTestLoader.loadTestsFromTestCase(testCaseClass=TestChip8InstructionList))

    return testSuite


if __name__ == '__main__':
    unitTestMain()
