from __future__ import annotations
from typing import TYPE_CHECKING, Type, ClassVar
from fixedint import UInt16
from ..instruction import Instruction
from architecture_simulator.uarch.toy.SvgVisValues import SvgVisValues
from architecture_simulator.util.custom_fixedints import UInt12
from dataclasses import dataclass

if TYPE_CHECKING:
    from architecture_simulator.uarch.toy.toy_architectural_state import (
        ToyArchitecturalState,
    )


@dataclass
class ToyInstruction(Instruction):
    """Base class for all Toy instructions.
    Instructions which do not need an address are directly based on this class.
    """

    mnemonic: ClassVar[str]
    opcode: ClassVar[int]
    length = 1

    def __post_init__(self):
        self.mnemonic = self.mnemonic.upper()

    def __repr__(self):
        return self.mnemonic.upper()

    def behavior(self, state: ToyArchitecturalState):
        """Make the instruction perform all of its actions on the given state."""

    def __eq__(self, other):
        """Useful for testing, since you can directly compare instructions."""
        if isinstance(other, ToyInstruction):
            return self.opcode == other.opcode
        return False

    def to_integer(self) -> int:
        """Get the machine code of the instruction as integer value.

        Returns:
            int: machine code
        """
        return self.opcode << 12

    def __int__(self) -> int:
        return self.to_integer()

    def to_binary(self) -> str:
        """Get the machine code of the instrution as 16 digit binary string.

        Returns:
            str: A 16 digit long binary string.
        """
        return "{:016b}".format(int(self))

    def to_hex(self) -> str:
        """Get the machine code of the instruction as 4 digit hexadecimal string.

        Returns:
            str: A 4 digit long hexadecimal string.
        """
        return "{:04X}".format(int(self))

    def op_code_value(self) -> int:
        """
        Return the op code of the instruction as a int.
        """
        return (int(self) >> 12) & 0xF

    def address_section_value(self) -> int:
        """
        Return the address section of a instruction, even if the instruction is no AddressTypeInstruction.
        """
        return int(self) & 0xFFF

    @classmethod
    def from_integer(cls, integer_instruction: int) -> ToyInstruction:
        """Turn a machine code integer into the corresponding instruction object.

        Args:
            integer_instruction (int): machine code of the instruction.

        Returns:
            ToyInstruction: The corresponding instruction object.
        """
        opcode = opcode = (integer_instruction >> 12) & 0xF
        address = integer_instruction & 0xFFF
        if opcode == 0:
            return STO(address)
        elif opcode == 1:
            return LDA(address)
        elif opcode == 2:
            return BRZ(address)
        elif opcode == 3:
            return ADD(address)
        elif opcode == 4:
            return SUB(address)
        elif opcode == 5:
            return OR(address)
        elif opcode == 6:
            return AND(address)
        elif opcode == 7:
            return XOR(address)
        elif opcode == 8:
            return NOT()
        elif opcode == 9:
            return INC()
        elif opcode == 10:
            return DEC()
        elif opcode == 11:
            return ZRO()
        else:
            return NOP()


@dataclass
class AddressTypeInstruction(ToyInstruction):
    """Base class for all instructions which do use an address.

    Args:
        address (int): Memory address to be used by the instruction.
    """

    address: int

    def __post_init__(self):
        self.address = self.address % 4096  # 12 bit address

    def __repr__(self):
        return f"{self.mnemonic.upper()} 0x{self.address:03X}"

    def __eq__(self, other):
        if isinstance(other, AddressTypeInstruction):
            return super().__eq__(other) and self.address == other.address
        return False

    def to_integer(self) -> int:
        return (self.opcode << 12) + self.address


class STO(AddressTypeInstruction):
    mnemonic = "STO"
    opcode = 0

    def behavior(self, state: ToyArchitecturalState):
        """MEM[address] = ACCU"""
        state.visualisation_values = SvgVisValues(alu_out=state.accu)
        state.memory.write_halfword(address=self.address, value=state.accu)


class LDA(AddressTypeInstruction):
    mnemonic = "LDA"
    opcode = 1

    def behavior(self, state: ToyArchitecturalState):
        """ACCU = MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            ram_out=read_value, alu_out=read_value
        )
        state.accu = read_value


class BRZ(AddressTypeInstruction):
    mnemonic = "BRZ"
    opcode = 2

    def behavior(self, state: ToyArchitecturalState):
        """PC = ADDRESS if (ACCU == 0)"""
        state.visualisation_values = SvgVisValues(jump=not state.accu)
        if not state.accu:
            state.set_current_pc(UInt12(self.address))
            state.performance_metrics.branch_count += 1


class ADD(AddressTypeInstruction):
    mnemonic = "ADD"
    opcode = 3

    def behavior(self, state: ToyArchitecturalState):
        """ACCU += MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            ram_out=read_value,
            alu_out=state.accu + read_value,
        )
        state.accu = state.accu + read_value


class SUB(AddressTypeInstruction):
    mnemonic = "SUB"
    opcode = 4

    def behavior(self, state: ToyArchitecturalState):
        """ACCU -= MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            ram_out=read_value,
            alu_out=state.accu - read_value,
        )
        state.accu = state.accu - read_value


class OR(AddressTypeInstruction):
    mnemonic = "OR"
    opcode = 5

    def behavior(self, state: ToyArchitecturalState):
        """ACCU |= MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            ram_out=read_value,
            alu_out=state.accu | read_value,
        )
        state.accu = state.accu | read_value


class AND(AddressTypeInstruction):
    mnemonic = "AND"
    opcode = 6

    def behavior(self, state: ToyArchitecturalState):
        """ACCU &= MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            ram_out=read_value,
            alu_out=state.accu & read_value,
        )
        state.accu = state.accu & read_value


class XOR(AddressTypeInstruction):
    mnemonic = "XOR"
    opcode = 7

    def behavior(self, state: ToyArchitecturalState):
        """ACCU ^= MEM[address]"""
        read_value = state.memory.read_halfword(address=self.address)
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            ram_out=read_value,
            alu_out=state.accu ^ read_value,
        )
        state.accu = state.accu ^ read_value


class NOT(ToyInstruction):
    mnemonic = "NOT"
    opcode = 8

    def behavior(self, state: ToyArchitecturalState):
        """ACCU = ~ACCU"""
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu, alu_out=~state.accu
        )
        state.accu = ~state.accu


class INC(ToyInstruction):
    mnemonic = "INC"
    opcode = 9

    def behavior(self, state: ToyArchitecturalState):
        """ACCU += 1"""
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            alu_out=state.accu + UInt16(1),
        )
        state.accu += UInt16(1)


class DEC(ToyInstruction):
    mnemonic = "DEC"
    opcode = 10

    def behavior(self, state: ToyArchitecturalState):
        """ACCU -= 1"""
        state.visualisation_values = SvgVisValues(
            accu_old=state.accu,
            alu_out=state.accu - UInt16(1),
        )
        state.accu -= UInt16(1)


class ZRO(ToyInstruction):
    mnemonic = "ZRO"
    opcode = 11

    def behavior(self, state: ToyArchitecturalState):
        """ACCU = 0"""
        state.visualisation_values = SvgVisValues(alu_out=UInt16(0))
        state.accu = UInt16(0)


class NOP(ToyInstruction):
    mnemonic = "NOP"
    opcode = 12

    def behavior(self, state: ToyArchitecturalState):
        """no operation"""
        state.visualisation_values = SvgVisValues()


instruction_map: dict[str, Type[ToyInstruction]] = {
    "STO": STO,
    "LDA": LDA,
    "BRZ": BRZ,
    "ADD": ADD,
    "SUB": SUB,
    "OR": OR,
    "AND": AND,
    "XOR": XOR,
    "NOT": NOT,
    "INC": INC,
    "DEC": DEC,
    "ZRO": ZRO,
    "NOP": NOP,
}
