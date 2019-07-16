        return decrypt(self._key, blob, aad)
class KeyStore:
import hmac
        raise InvalidSignature('mac mismatch')

from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct

        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
