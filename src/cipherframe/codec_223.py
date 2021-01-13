BLOCK_SIZE = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n
