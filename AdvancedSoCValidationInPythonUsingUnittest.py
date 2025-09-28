import unittest

class SoC:
    """Simple SoC model with registers and reset."""
    def __init__(self):
        # Default register values after reset
        self.default_registers = {
            0x00: 0x00,
            0x04: 0x11,
            0x08: 0x22,
            0x0C: 0x33
        }
        self.registers = dict(self.default_registers)

    def reset(self):
        """Simulate TRST (test reset) by restoring defaults."""
        self.registers = dict(self.default_registers)

    def read_register(self, addr):
        """Read register value."""
        return self.registers.get(addr, None)

    def write_register(self, addr, value):
        """Write to register if valid address."""
        if addr in self.registers:
            self.registers[addr] = value
            return True
        return False


class TestSoC(unittest.TestCase):
    def setUp(self):
        """Fresh SoC instance before each test."""
        self.soc = SoC()

    def test_register_write_and_read(self):
        self.soc.write_register(0x00, 0xAB)
        self.assertEqual(self.soc.read_register(0x00), 0xAB)

    def test_invalid_address(self):
        self.assertIsNone(self.soc.read_register(0x100))
        self.assertFalse(self.soc.write_register(0x200, 0x55))

    def test_reset_restores_defaults(self):
        # Modify some registers
        self.soc.write_register(0x04, 0x77)
        self.soc.write_register(0x08, 0x88)
        # Reset SoC
        self.soc.reset()
        # Check default values
        self.assertEqual(self.soc.read_register(0x04), 0x11)
        self.assertEqual(self.soc.read_register(0x08), 0x22)

    def test_multiple_writes(self):
        values = {0x00: 0xAA, 0x04: 0xBB, 0x08: 0xCC}
        for addr, val in values.items():
            self.soc.write_register(addr, val)
        for addr, val in values.items():
            self.assertEqual(self.soc.read_register(addr), val)


if __name__ == "__main__":
    print("Running advanced SoC validation with reset (TRST)...\n")
    unittest.main(verbosity=2)