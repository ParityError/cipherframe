    def __init__(self, key: bytes):
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def fingerprint(public_key: bytes) -> str:
