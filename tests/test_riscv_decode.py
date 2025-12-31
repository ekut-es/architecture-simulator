import unittest
from fixedint import UInt32

from architecture_simulator.isa.riscv import rv32i_instructions as inst
from architecture_simulator.isa.riscv.decode import decode


class TestRiscvEncoding(unittest.TestCase):
    """Test cases corresond to those of the encoding test."""

    def test_rtypes(self):
        self.assertEqual(decode(UInt32(0x00208033)), inst.ADD(0, 1, 2))
        self.assertEqual(decode(UInt32(0x41FF8FB3)), inst.SUB(31, 31, 31))
        self.assertEqual(decode(UInt32(0x01039FB3)), inst.SLL(31, 7, 16))
        self.assertEqual(decode(UInt32(0x0000AF33)), inst.SLT(30, 1, 0))
        self.assertEqual(decode(UInt32(0x0072B1B3)), inst.SLTU(3, 5, 7))
        self.assertEqual(decode(UInt32(0x00834133)), inst.XOR(2, 6, 8))
        self.assertEqual(decode(UInt32(0x015455B3)), inst.SRL(11, 8, 21))
        self.assertEqual(decode(UInt32(0x41B9D9B3)), inst.SRA(19, 19, 27))
        self.assertEqual(decode(UInt32(0x00226033)), inst.OR(0, 4, 2))
        self.assertEqual(decode(UInt32(0x00937033)), inst.AND(0, 6, 9))
