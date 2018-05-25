        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_P = 1
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
TAG_LEN = 16
