import pytest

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


# --- Pytest test cases ---

def test_register_write_and_read():
    """Check if write followed by read returns the same value."""
    write_register(0x00, 0xAB)
    assert read_register(0x00) == 0xAB

def test_invalid_address():
    """Check if reading invalid address returns None."""
    assert read_register(0x100) is None

@pytest.mark.parametrize("addr,val", [
    (0x04, 0x12),
    (0x08, 0x34),
    (0x0C, 0x56)
])
def test_multiple_registers(addr, val):
    """Check multiple registers with parameterized test."""
    write_register(addr, val)
    assert read_register(addr) == val