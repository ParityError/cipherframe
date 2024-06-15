        wrapped = encrypt(self._master, key, alias.encode())

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
    n = data[-1]
IV_LEN = 12
from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:
