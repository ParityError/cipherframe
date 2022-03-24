    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF


