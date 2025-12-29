import unittest

from architecture_simulator.isa.riscv import rv32i_instructions as inst


class TestRiscvEncoding(unittest.TestCase):
    """All tests were compared against https://luplab.gitlab.io/rvcodecjs"""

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

    def test_itypes(self):
        self.assertEqual(inst.ADDI(0, 0, 0).encode(), 0x00000013)
        self.assertEqual(inst.SLTI(1, 31, 2047).encode(), 0x7FFFA093)
        self.assertEqual(inst.SLTIU(2, 3, -2048).encode(), 0x8001B113)
        self.assertEqual(inst.XORI(4, 5, -1).encode(), 0xFFF2C213)
        self.assertEqual(inst.ORI(6, 7, -5).encode(), 0xFFB3E313)
        self.assertEqual(inst.ANDI(8, 9, -11).encode(), 0xFF54F413)
        self.assertEqual(inst.SLLI(10, 11, 31).encode(), 0x01F59513)
        self.assertEqual(inst.SRLI(12, 13, 0).encode(), 0x0006D613)
        self.assertEqual(inst.SRAI(14, 15, 21).encode(), 0x4157D713)
        self.assertEqual(inst.LB(16, 17, 3).encode(), 0x00388803)
        self.assertEqual(inst.LH(18, 19, 5).encode(), 0x00599903)
        self.assertEqual(inst.LW(20, 21, 7).encode(), 0x007AAA03)
        self.assertEqual(inst.LBU(22, 23, 1011).encode(), 0x3F3BCB03)
        self.assertEqual(inst.LHU(24, 25, -2031).encode(), 0x811CDC03)
        self.assertEqual(inst.JALR(26, 27, 1911).encode(), 0x777D8D67)
        self.assertEqual(inst.ECALL(28, 29, 111).encode(), 0x00000073)
        self.assertEqual(inst.EBREAK(30, 31, 1823).encode(), 0x00100073)

    def test_stypes(self):
        # two tests per instruction to thoroughly test immediate encoding
        self.assertEqual(inst.SB(31, 11, -456).encode(), 0xE2BF8C23)
        self.assertEqual(inst.SB(31, 11, 456).encode(), 0x1CBF8423)
        self.assertEqual(inst.SH(28, 4, -2048).encode(), 0x804E1023)
        self.assertEqual(inst.SH(28, 4, -1).encode(), 0xFE4E1FA3)
        self.assertEqual(inst.SW(16, 0, 1).encode(), 0x000820A3)
        self.assertEqual(inst.SW(16, 0, 2047).encode(), 0x7E082FA3)

    def test_btypes(self):
        self.assertEqual(inst.BEQ(0, 1, 1).encode(), 0x00100063)
        self.assertEqual(inst.BNE(31, 30, -1).encode(), 0xFFEF9FE3)
        self.assertEqual(inst.BLT(14, 8, -4).encode(), 0xFE874EE3)
        self.assertEqual(inst.BGE(9, 6, 222).encode(), 0x0C64DF63)
        self.assertEqual(inst.BLTU(2, 28, 4094).encode(), 0x7FC16FE3)
        self.assertEqual(inst.BGEU(13, 27, -4096).encode(), 0x81B6F063)

    def test_utypes(self):
        self.assertEqual(inst.LUI(11, -217090).encode(), 0xCAFFE5B7)
        self.assertEqual(inst.LUI(17, 218417).encode(), 0x355318B7)
        self.assertEqual(inst.LUI(29, 524287).encode(), 0x7FFFFEB7)
        self.assertEqual(inst.AUIPC(0, -1).encode(), 0xFFFFF017)
        self.assertEqual(inst.AUIPC(31, 4112).encode(), 0x01010F97)
        self.assertEqual(inst.AUIPC(6, -524288).encode(), 0x80000317)

    def test_jtypes(self):
        self.assertEqual(inst.JAL(31, 1).encode(), 0x00000FEF)
        self.assertEqual(inst.JAL(30, 1048575).encode(), 0x7FFFFF6F)
        self.assertEqual(inst.JAL(29, -2097152).encode(), 0x00000EEF)
        self.assertEqual(inst.JAL(0, -136780).encode(), 0x9B5DE06F)
        self.assertEqual(inst.JAL(10, 324858).encode(), 0x4FA4F56F)

    def test_csrtypes(self):
        self.assertEqual(inst.CSRRW(0, 0, 0).encode(), 0x00001073)
        self.assertEqual(inst.CSRRS(31, 2047, 22).encode(), 0x7FFB2FF3)
        self.assertEqual(inst.CSRRC(4, 1111, 15).encode(), 0x4577B273)

    def test_csritypes(self):
        self.assertEqual(inst.CSRRWI(0, 0, 1).encode(), 0x0000D073)
        self.assertEqual(inst.CSRRSI(31, 2047, 31).encode(), 0x7FFFEFF3)
        self.assertEqual(inst.CSRRCI(4, 1111, 15).encode(), 0x4577F273)

    def test_mul_extension(self):
        self.assertEqual(inst.MUL(1, 2, 3).encode(), 0x023100B3)
        self.assertEqual(inst.MULH(4, 5, 6).encode(), 0x02629233)
        self.assertEqual(inst.MULHU(0, 31, 17).encode(), 0x031FB033)
        self.assertEqual(inst.MULHSU(13, 16, 19).encode(), 0x033826B3)
        self.assertEqual(inst.DIV(22, 23, 24).encode(), 0x038BCB33)
        self.assertEqual(inst.DIVU(7, 9, 8).encode(), 0x0284D3B3)
        self.assertEqual(inst.REM(25, 26, 19).encode(), 0x033D6CB3)
        self.assertEqual(inst.REMU(24, 14, 15).encode(), 0x02F77C33)
