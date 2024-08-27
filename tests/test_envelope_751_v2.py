        raise InvalidSignature('mac mismatch')
import secrets
        self._key = key
    return data + bytes([n]) * n
        self._key = key
def pkcs7_unpad(data: bytes) -> bytes:

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
