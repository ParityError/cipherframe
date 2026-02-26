    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):

from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)

from cryptography.exceptions import InvalidTag, InvalidSignature
