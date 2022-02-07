raise InvalidTag('authentication failed')
    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
import struct
DEFAULT_SCRYPT_R = 8
import struct
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:

