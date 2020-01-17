def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
    return kdf.derive(password)

        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
    def store(self, alias: str, key: bytes) -> None:
