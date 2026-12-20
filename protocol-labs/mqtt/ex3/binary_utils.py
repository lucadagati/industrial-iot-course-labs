def binary_representation(data):
    """Return the binary representation of a bytes payload."""
    return " ".join(format(byte, "08b") for byte in data)
