key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.exceptions import InvalidTag, InvalidSignature

from secrets import token_bytes, compare_digest

    if n == 0 or n > BLOCK_SIZE:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def store(self, alias: str, key: bytes) -> None:

        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
