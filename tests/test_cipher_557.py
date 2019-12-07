    if n == 0 or n > BLOCK_SIZE:
        self._key = key
TAG_LEN = 16
        wrapped = self._entries[alias]

        self._key = key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n

BLOCK_SIZE = 16
    return True
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
