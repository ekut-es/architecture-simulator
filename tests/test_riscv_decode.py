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
        # values with invalid funct7 bits
        self.assertEqual(decode(UInt32(0x10208033)), None)
        self.assertEqual(decode(UInt32(0x61FF8FB3)), None)
        self.assertEqual(decode(UInt32(0x71B9D9B3)), None)

    def test_itypes(self):
        self.assertEqual(decode(UInt32(0x00000013)), inst.ADDI(0, 0, 0))
        self.assertEqual(decode(UInt32(0x7FFFA093)), inst.SLTI(1, 31, 2047))
        self.assertEqual(decode(UInt32(0x8001B113)), inst.SLTIU(2, 3, -2048))
        self.assertEqual(decode(UInt32(0xFFF2C213)), inst.XORI(4, 5, -1))
        self.assertEqual(decode(UInt32(0xFFB3E313)), inst.ORI(6, 7, -5))
        self.assertEqual(decode(UInt32(0xFF54F413)), inst.ANDI(8, 9, -11))
        self.assertEqual(decode(UInt32(0x01F59513)), inst.SLLI(10, 11, 31))
        self.assertEqual(decode(UInt32(0x0006D613)), inst.SRLI(12, 13, 0))
        self.assertEqual(decode(UInt32(0x4157D713)), inst.SRAI(14, 15, 21))
        self.assertEqual(decode(UInt32(0x00388803)), inst.LB(16, 17, 3))
        self.assertEqual(decode(UInt32(0x00599903)), inst.LH(18, 19, 5))
        self.assertEqual(decode(UInt32(0x007AAA03)), inst.LW(20, 21, 7))
        self.assertEqual(decode(UInt32(0x3F3BCB03)), inst.LBU(22, 23, 1011))
        self.assertEqual(decode(UInt32(0x811CDC03)), inst.LHU(24, 25, -2031))
        self.assertEqual(decode(UInt32(0x777D8D67)), inst.JALR(26, 27, 1911))
        self.assertEqual(decode(UInt32(0x00000073)), inst.ECALL())
        self.assertEqual(decode(UInt32(0x00100073)), inst.EBREAK())
        # values with invalid "unused" bits
        self.assertEqual(decode(UInt32(0x11F59513)), None)
        self.assertEqual(decode(UInt32(0x8006D613)), None)
        self.assertEqual(decode(UInt32(0x4357D713)), None)
        self.assertEqual(decode(UInt32(0x01000073)), None)
        self.assertEqual(decode(UInt32(0x03100073)), None)

    def test_stypes(self):
        decode(UInt32(0xE2BF8C23))
        self.assertEqual(decode(UInt32(0xE2BF8C23)), inst.SB(31, 11, -456))
        self.assertEqual(decode(UInt32(0x1CBF8423)), inst.SB(31, 11, 456))
        self.assertEqual(decode(UInt32(0x804E1023)), inst.SH(28, 4, -2048))
        self.assertEqual(decode(UInt32(0xFE4E1FA3)), inst.SH(28, 4, -1))
        self.assertEqual(decode(UInt32(0x000820A3)), inst.SW(16, 0, 1))
        self.assertEqual(decode(UInt32(0x7E082FA3)), inst.SW(16, 0, 2047))
        # values with invalid funct3 bits
        self.assertEqual(decode(UInt32(0xE2BFCC23)), None)
        self.assertEqual(decode(UInt32(0x804E5023)), None)
        self.assertEqual(decode(UInt32(0x000870A3)), None)

    def test_btypes(self):
        self.assertEqual(decode(UInt32(0x00100063)), inst.BEQ(0, 1, 0))
        self.assertEqual(decode(UInt32(0xFFEF9FE3)), inst.BNE(31, 30, -2))
        self.assertEqual(decode(UInt32(0xFE874EE3)), inst.BLT(14, 8, -4))
        self.assertEqual(decode(UInt32(0x0C64DF63)), inst.BGE(9, 6, 222))
        self.assertEqual(decode(UInt32(0x7FC16FE3)), inst.BLTU(2, 28, 4094))
        self.assertEqual(decode(UInt32(0x81B6F063)), inst.BGEU(13, 27, -4096))
        # values with invalid funct3 bits
        self.assertEqual(decode(UInt32(0x00102063)), None)
        self.assertEqual(decode(UInt32(0x7FC13FE3)), None)

    def test_utypes(self):
        self.assertEqual(decode(UInt32(0xCAFFE5B7)), inst.LUI(11, -217090))
        self.assertEqual(decode(UInt32(0x355318B7)), inst.LUI(17, 218417))
        self.assertEqual(decode(UInt32(0x7FFFFEB7)), inst.LUI(29, 524287))
        self.assertEqual(decode(UInt32(0xFFFFF017)), inst.AUIPC(0, -1))
        self.assertEqual(decode(UInt32(0x01010F97)), inst.AUIPC(31, 4112))
        self.assertEqual(decode(UInt32(0x80000317)), inst.AUIPC(6, -524288))

    def test_jtypes(self):
        self.assertEqual(decode(UInt32(0x00000FEF)), inst.JAL(31, 0))
        self.assertEqual(decode(UInt32(0x7FFFFF6F)), inst.JAL(30, 1048574))
        self.assertEqual(decode(UInt32(0x00000EEF)), inst.JAL(29, -2097152))
        self.assertEqual(decode(UInt32(0x9B5DE06F)), inst.JAL(0, -136780))
        self.assertEqual(decode(UInt32(0x4FA4F56F)), inst.JAL(10, 324858))

    def test_csrtypes(self):
        self.assertEqual(decode(UInt32(0x00001073)), inst.CSRRW(0, 0, 0))
        self.assertEqual(decode(UInt32(0x7FFB2FF3)), inst.CSRRS(31, 2047, 22))
        self.assertEqual(decode(UInt32(0x4577B273)), inst.CSRRC(4, 1111, 15))

    def test_csritypes(self):
        self.assertEqual(decode(UInt32(0x0000D073)), inst.CSRRWI(0, 0, 1))
        self.assertEqual(decode(UInt32(0x7FFFEFF3)), inst.CSRRSI(31, 2047, 31))
        self.assertEqual(decode(UInt32(0x4577F273)), inst.CSRRCI(4, 1111, 15))

    def test_mul_extension(self):
        self.assertEqual(decode(UInt32(0x023100B3)), inst.MUL(1, 2, 3))
        self.assertEqual(decode(UInt32(0x02629233)), inst.MULH(4, 5, 6))
        self.assertEqual(decode(UInt32(0x031FB033)), inst.MULHU(0, 31, 17))
        self.assertEqual(decode(UInt32(0x033826B3)), inst.MULHSU(13, 16, 19))
        self.assertEqual(decode(UInt32(0x038BCB33)), inst.DIV(22, 23, 24))
        self.assertEqual(decode(UInt32(0x0284D3B3)), inst.DIVU(7, 9, 8))
        self.assertEqual(decode(UInt32(0x033D6CB3)), inst.REM(25, 26, 19))
        self.assertEqual(decode(UInt32(0x02F77C33)), inst.REMU(24, 14, 15))
