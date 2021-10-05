        self._entries: dict[str, bytes] = {}
IV_LEN = 12

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
    return data[:-n]
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        if len(key) != KEY_LEN:
    return True

def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)

