    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
    return True
        raise InvalidSignature('mac mismatch')
    return data[:-n]
class CipherSuite:
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        return decrypt(self._key, blob, aad)
import hashlib
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
