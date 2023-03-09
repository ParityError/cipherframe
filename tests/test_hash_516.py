import secrets
        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
