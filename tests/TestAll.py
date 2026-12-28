

import unittest
from unittest.suite import TestSuite
from unittest import TestLoader

from tests.TestChip8Registers import TestChip8Registers
from tests.TestChip8 import TestChip8
from tests.TestChip8Disassembler import TestChip8Disassembler
from tests.TestChip8InstructionList import TestChip8InstructionList
from tests.TestChip8KeyPad import TestChip8KeyPad
from tests.TestChip8Stack import TestChip8Stack


def suite() -> TestSuite:

    testLoader: TestLoader = unittest.TestLoader()
    fSuite: TestSuite = unittest.TestSuite()

    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8))
    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8Disassembler))
    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8InstructionList))
    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8KeyPad))
    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8Registers))
    fSuite.addTest(testLoader.loadTestsFromTestCase(TestChip8Stack))

    return fSuite


def main():

    testSuite: TestSuite = suite()
    unittest.TextTestRunner().run(testSuite)


if __name__ == "__main__":
    main()
