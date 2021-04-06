DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

nonce = token_bytes(IV_LEN)

    return data[:-n]
