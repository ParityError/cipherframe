
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return data[:-n]
        return decrypt(self._key, blob, aad)
    if not compare_digest(actual, expected):
import hmac
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
