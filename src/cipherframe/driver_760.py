from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
