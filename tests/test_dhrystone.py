import re
from unittest import TestCase
from architecture_simulator.simulation.riscv_simulation import RiscvSimulation
from pathlib import Path


class TestDhrystone(TestCase):
    def test_dhrystone(self):
        simulation = RiscvSimulation()
        dhry_path = Path(__file__).parent / "riscv_programs" / "dhrystone.s"
        program = dhry_path.read_text()
        simulation.load_program(program)
        simulation.run()
        self.assertTrue(simulation.is_done())
        self.assertEqual(simulation.get_exit_code(), 0)

        # the program has no data labels, but the disassembler comments
        # contain the addresses of the globals, e.g. "# 68f8 <Int_Glob>"
        symbols = {
            name: int(address, 16)
            for address, name in re.findall(r"# ([0-9a-f]+) <(\w+)>", program)
        }
        number_of_runs = 50
        # expected final values of the globals as given in the Dhrystone source
        memory = simulation.state.memory
        self.assertEqual(memory.read_word(symbols["Int_Glob"]), 5)
        self.assertEqual(memory.read_word(symbols["Bool_Glob"]), 1)
        self.assertEqual(memory.read_byte(symbols["Ch_1_Glob"]), ord("A"))
        self.assertEqual(memory.read_byte(symbols["Ch_2_Glob"]), ord("B"))
        # Arr_1_Glob[8]
        self.assertEqual(memory.read_word(symbols["Arr_1_Glob"] + 8 * 4), 7)
        # Arr_2_Glob[8][7], Arr_2_Glob is int[50][50]
        self.assertEqual(
            memory.read_word(symbols["Arr_2_Glob"] + (8 * 50 + 7) * 4),
            number_of_runs + 10,
        )
