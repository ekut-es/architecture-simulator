from .rv32i_instructions import (
    BTypeInstruction,
    CSRITypeInstruction,
    CSRTypeInstruction,
    ITypeInstruction,
    JTypeInstruction,
    RTypeInstruction,
    RiscvInstruction,
    STypeInstruction,
    UTypeInstruction,
)
from typing import Optional, Union
import fixedint
from . import rv32i_instructions as instr

from architecture_simulator.util.fixedint_cat import concat


def decode(value: fixedint.UInt32) -> Optional[RiscvInstruction]:
    """Turns a 32 bit value into the corresponding instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[RiscvInstruction]: None if the value is invalid or
            unsupported by the simulator. Else the corresponding instruction.
    """
    opcode = value[:7]
    match opcode:
        case 0b0110011:
            return decode_rtype(value)
        case 0b0010011 | 0b0000011 | 0b1100111 | 0b1110011:
            return decode_itype_csrtype(value)
        case 0b0100011:
            return decode_stype(value)
        case 0b1100011:
            return decode_btype(value)
        case 0b0110111 | 0b0010111:
            return decode_utype(value)
        case 0b1101111:
            return decode_jtype(value)
    return None


def decode_rtype(value: fixedint.UInt32) -> Optional[RTypeInstruction]:
    """Turns a 32 bit value into the corresponding R-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[RTypeInstruction]: None if the value is invalid, unsupported by the
            simulator or not an R-Type instruction. Else the corresponding instruction.
    """
    opcode = value[:7]
    rd = int(value[7:12])
    funct3 = int(value[12:15])
    rs1 = int(value[15:20])
    rs2 = int(value[20:25])
    funct7 = int(value[25:32])
    if opcode != 0b0110011:
        return None
    match funct3, funct7:
        case 0b000, 0b0000000:
            return instr.ADD(rd=rd, rs1=rs1, rs2=rs2)
        case 0b000, 0b0100000:
            return instr.SUB(rd=rd, rs1=rs1, rs2=rs2)
        case 0b001, 0b0000000:
            return instr.SLL(rd=rd, rs1=rs1, rs2=rs2)
        case 0b010, 0b0000000:
            return instr.SLT(rd=rd, rs1=rs1, rs2=rs2)
        case 0b011, 0b0000000:
            return instr.SLTU(rd=rd, rs1=rs1, rs2=rs2)
        case 0b100, 0b0000000:
            return instr.XOR(rd=rd, rs1=rs1, rs2=rs2)
        case 0b101, 0b0000000:
            return instr.SRL(rd=rd, rs1=rs1, rs2=rs2)
        case 0b101, 0b0100000:
            return instr.SRA(rd=rd, rs1=rs1, rs2=rs2)
        case 0b110, 0b0000000:
            return instr.OR(rd=rd, rs1=rs1, rs2=rs2)
        case 0b111, 0b0000000:
            return instr.AND(rd=rd, rs1=rs1, rs2=rs2)
        case 0b000, 0b0000001:
            return instr.MUL(rd=rd, rs1=rs1, rs2=rs2)
        case 0b001, 0b0000001:
            return instr.MULH(rd=rd, rs1=rs1, rs2=rs2)
        case 0b011, 0b0000001:
            return instr.MULHU(rd=rd, rs1=rs1, rs2=rs2)
        case 0b010, 0b0000001:
            return instr.MULHSU(rd=rd, rs1=rs1, rs2=rs2)
        case 0b100, 0b0000001:
            return instr.DIV(rd=rd, rs1=rs1, rs2=rs2)
        case 0b101, 0b0000001:
            return instr.DIVU(rd=rd, rs1=rs1, rs2=rs2)
        case 0b110, 0b0000001:
            return instr.REM(rd=rd, rs1=rs1, rs2=rs2)
        case 0b111, 0b0000001:
            return instr.REMU(rd=rd, rs1=rs1, rs2=rs2)
    return None


def decode_itype_csrtype(
    value: fixedint.UInt32,
) -> Union[ITypeInstruction, CSRTypeInstruction, CSRITypeInstruction, None]:
    """Turns a 32 bit value into the corresponding I-/CSR-/CSRI-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Union[ITypeInstruction, CSRTypeInstruction, CSRITypeInstruction, None]: None
            if the value is invalid, unsupported by the simulator or the instruction
            would not be of a valid type. Else the corresponding instruction.
    """
    opcode = value[:7]
    rd = int(value[7:12])
    funct3 = int(value[12:15])
    rs1 = int(value[15:20])
    imm = int(value[20:32])
    match opcode, funct3:
        case 0b0010011, 0b000:
            return instr.ADDI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b010:
            return instr.SLTI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b011:
            return instr.SLTIU(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b100:
            return instr.XORI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b110:
            return instr.ORI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b111:
            return instr.ANDI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b001:
            if value[25:32] == 0:
                return instr.SLLI(rd=rd, rs1=rs1, imm=imm)
        case 0b0010011, 0b101:
            if value[25:32] == 0:
                return instr.SRLI(rd=rd, rs1=rs1, imm=imm)
            elif value[25:32] == 0b0100000:
                return instr.SRAI(rd=rd, rs1=rs1, imm=imm)
        case 0b0000011, 0b000:
            return instr.LB(rd=rd, rs1=rs1, imm=imm)
        case 0b0000011, 0b001:
            return instr.LH(rd=rd, rs1=rs1, imm=imm)
        case 0b0000011, 0b010:
            return instr.LW(rd=rd, rs1=rs1, imm=imm)
        case 0b0000011, 0b100:
            return instr.LBU(rd=rd, rs1=rs1, imm=imm)
        case 0b0000011, 0b101:
            return instr.LHU(rd=rd, rs1=rs1, imm=imm)
        case 0b1100111, 0b000:
            return instr.JALR(rd=rd, rs1=rs1, imm=imm)
        case 0b1110011, 0b000:
            if value == 0x00000073:
                return instr.ECALL()
            elif value == 0x00100073:
                return instr.EBREAK()
        case 0b1110011, 0b001:
            return instr.CSRRW(rd=rd, csr=imm, rs1=rs1)
        case 0b1110011, 0b010:
            return instr.CSRRS(rd=rd, csr=imm, rs1=rs1)
        case 0b1110011, 0b011:
            return instr.CSRRC(rd=rd, csr=imm, rs1=rs1)
        case 0b1110011, 0b101:
            return instr.CSRRWI(rd=rd, csr=imm, uimm=rs1)
        case 0b1110011, 0b110:
            return instr.CSRRSI(rd=rd, csr=imm, uimm=rs1)
        case 0b1110011, 0b111:
            return instr.CSRRCI(rd=rd, csr=imm, uimm=rs1)
    return None


def decode_stype(value: fixedint.UInt32) -> Optional[STypeInstruction]:
    """Turns a 32 bit value into the corresponding S-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[STypeInstruction]: None if the value is invalid, unsupported by the
            simulator or not an S-Type instruction. Else the corresponding instruction.
    """
    opcode = value[:7]
    funct3 = int(value[12:15])
    rs1 = int(value[15:20])
    rs2 = int(value[20:25])
    imm = int(concat(value[7:12], value[25:32]))
    if opcode != 0b0100011:
        return None
    match funct3:
        case 0b000:
            return instr.SB(rs1=rs1, rs2=rs2, imm=imm)
        case 0b001:
            return instr.SH(rs1=rs1, rs2=rs2, imm=imm)
        case 0b010:
            return instr.SW(rs1=rs1, rs2=rs2, imm=imm)
    return None


def decode_btype(value: fixedint.UInt32) -> Optional[BTypeInstruction]:
    """Turns a 32 bit value into the corresponding B-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[BTypeInstruction]: None if the value is invalid, unsupported by the
            simulator or not an B-Type instruction. Else the corresponding instruction.
    """
    opcode = value[:7]
    funct3 = int(value[12:15])
    rs1 = int(value[15:20])
    rs2 = int(value[20:25])
    imm = int(
        concat(
            fixedint.FixedInt(1, False)(0),
            value[8:12],
            value[25:31],
            value[7:8],
            value[31:32],
        )
    )
    if opcode != 0b1100011:
        return None
    match funct3:
        case 0b000:
            return instr.BEQ(rs1=rs1, rs2=rs2, imm=imm)
        case 0b001:
            return instr.BNE(rs1=rs1, rs2=rs2, imm=imm)
        case 0b100:
            return instr.BLT(rs1=rs1, rs2=rs2, imm=imm)
        case 0b101:
            return instr.BGE(rs1=rs1, rs2=rs2, imm=imm)
        case 0b110:
            return instr.BLTU(rs1=rs1, rs2=rs2, imm=imm)
        case 0b111:
            return instr.BGEU(rs1=rs1, rs2=rs2, imm=imm)
    return None


def decode_utype(value: fixedint.UInt32) -> Optional[UTypeInstruction]:
    """Turns a 32 bit value into the corresponding U-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[UTypeInstruction]: None if the value is invalid, unsupported by the
            simulator or not an U-Type instruction. Else the corresponding instruction.
    """
    opcode = value[:7]
    rd = int(value[7:12])
    imm = int(value[12:32])
    match opcode:
        case 0b0110111:
            return instr.LUI(rd=rd, imm=imm)
        case 0b0010111:
            return instr.AUIPC(rd=rd, imm=imm)
    return None


def decode_jtype(value: fixedint.UInt32) -> Optional[JTypeInstruction]:
    """Turns a 32 bit value into the corresponding J-Type instruction.

    Args:
        value (fixedint.UInt32): Encoded instruction.

    Returns:
        Optional[JTypeInstruction]: None if the value is invalid, unsupported by the
            simulator or not an J-Type instruction. Else the corresponding instruction.
    """
    opcode = value[:7]
    if opcode != 0b1101111:
        return None
    rd = int(value[7:12])
    imm = int(
        concat(
            fixedint.FixedInt(1, False)(0),
            value[21:31],
            value[20:21],
            value[12:20],
            value[31:32],
        )
    )
    return instr.JAL(rd=rd, imm=imm)
