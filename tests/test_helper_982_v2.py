
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16

        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)
