    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
        self._entries[alias] = wrapped
    return kdf.derive(password)
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
