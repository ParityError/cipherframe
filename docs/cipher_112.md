def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
