    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
