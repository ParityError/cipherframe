    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_P = 1

        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16

        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
