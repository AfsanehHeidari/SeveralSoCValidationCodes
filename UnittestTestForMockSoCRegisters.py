import unittest

# Mock SoC register map
soc_registers = {
    0x00: 0x00,
    0x04: 0x00,
    0x08: 0x00,
    0x0C: 0x00
}

def read_register(addr):
    return soc_registers.get(addr, None)

def write_register(addr, value):
    if addr in soc_registers:
        soc_registers[addr] = value
        return True
    return False


# --- Unit test cases using unittest ---
class TestSoCRegisters(unittest.TestCase):

    def test_register_write_and_read(self):
    
        write_register(0x00, 0xAB)
        self.assertEqual(read_register(0x00), 0xAB)

    def test_invalid_address(self):
        
        self.assertIsNone(read_register(0x100))

    def test_multiple_registers(self):
        
        test_values = {
            0x04: 0x12,
            0x08: 0x34,
            0x0C: 0x56
        }
        for addr, val in test_values.items():
            write_register(addr, val)
            self.assertEqual(read_register(addr), val)


# Run the tests
if __name__ == "__main__":
    print("Running SoC validation test suite...\n")
    unittest.main(verbosity=2)