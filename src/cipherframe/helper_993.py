def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
KEY_LEN = 32
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:

raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
