from .rv32i_instructions import (
    ADD,
    AND,
    BTypeInstruction,
    CSRITypeInstruction,
    CSRTypeInstruction,
    ITypeInstruction,
    JTypeInstruction,
    OR,
    RTypeInstruction,
    RiscvInstruction,
    SLL,
    SLT,
    SLTU,
    SRA,
    SRL,
    STypeInstruction,
    SUB,
    UTypeInstruction,
    XOR,
)
from typing import Optional, Union
import fixedint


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
            return decode_itype(value)
        case 0b0100011:
            return decode_stype(value)
        case 0b1100011:
            return decode_btype(value)
        case 0b0110111 | 0b0010111:
            return decode_utype(value)
        case 0b1101111:
            return decode_jtype(value)
        case 0b1110011:
            return decode_csrtype(value)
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
    if opcode != 0b0110011:
        return None
    rd = int(value[7:12])
    rs1 = int(value[15:20])
    rs2 = int(value[20:25])
    funct3 = int(value[12:15])
    funct7 = int(value[25:32])
    match funct3, funct7:
        case 0b000, 0b0000000:
            return ADD(rd=rd, rs1=rs1, rs2=rs2)
        case 0b000, 0b0100000:
            return SUB(rd=rd, rs1=rs1, rs2=rs2)
        case 0b001, 0b0000000:
            return SLL(rd=rd, rs1=rs1, rs2=rs2)
        case 0b010, 0b0000000:
            return SLT(rd=rd, rs1=rs1, rs2=rs2)
        case 0b011, 0b0000000:
            return SLTU(rd=rd, rs1=rs1, rs2=rs2)
        case 0b100, 0b0000000:
            return XOR(rd=rd, rs1=rs1, rs2=rs2)
        case 0b101, 0b0000000:
            return SRL(rd=rd, rs1=rs1, rs2=rs2)
        case 0b101, 0b0100000:
            return SRA(rd=rd, rs1=rs1, rs2=rs2)
        case 0b110, 0b0000000:
            return OR(rd=rd, rs1=rs1, rs2=rs2)
        case 0b111, 0b0000000:
            return AND(rd=rd, rs1=rs1, rs2=rs2)
    return None


def decode_itype(value: fixedint.UInt32) -> Optional[ITypeInstruction]:
    ...


def decode_stype(value: fixedint.UInt32) -> Optional[STypeInstruction]:
    ...


def decode_btype(value: fixedint.UInt32) -> Optional[BTypeInstruction]:
    ...


def decode_utype(value: fixedint.UInt32) -> Optional[UTypeInstruction]:
    ...


def decode_jtype(value: fixedint.UInt32) -> Optional[JTypeInstruction]:
    ...


def decode_csrtype(
    value: fixedint.UInt32,
) -> Union[CSRTypeInstruction, CSRITypeInstruction, None]:
    ...
