    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')

tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


        return decrypt(self._key, blob, aad)

