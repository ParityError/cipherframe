        self._entries[alias] = wrapped

from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):

        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
