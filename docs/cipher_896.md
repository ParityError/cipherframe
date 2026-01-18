        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
    return data + bytes([n]) * n

from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
