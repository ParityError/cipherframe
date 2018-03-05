from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n

        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
