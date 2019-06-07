from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
