import unittest

from architecture_simulator.isa.riscv import rv32i_instructions as inst


class TestRiscvEncoding(unittest.TestCase):
    def test_rtypes(self):
        self.assertEqual(inst.ADD(0, 1, 2).encode(), 0x00208033)
        self.assertEqual(inst.SUB(31, 31, 31).encode(), 0x41FF8FB3)
        self.assertEqual(inst.SLL(31, 7, 16).encode(), 0x01039FB3)
        self.assertEqual(inst.SLT(30, 1, 0).encode(), 0x0000AF33)
        self.assertEqual(inst.SLTU(3, 5, 7).encode(), 0x0072B1B3)
        self.assertEqual(inst.XOR(2, 6, 8).encode(), 0x00834133)
        self.assertEqual(inst.SRL(11, 8, 21).encode(), 0x015455B3)
        self.assertEqual(inst.SRA(19, 19, 27).encode(), 0x41B9D9B3)
        self.assertEqual(inst.OR(0, 4, 2).encode(), 0x00226033)
        self.assertEqual(inst.AND(0, 6, 9).encode(), 0x00937033)
