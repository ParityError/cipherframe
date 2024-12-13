        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
        self._entries: dict[str, bytes] = {}

    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)
