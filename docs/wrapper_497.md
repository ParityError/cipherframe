import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
