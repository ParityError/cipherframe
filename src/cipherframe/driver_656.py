from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8

