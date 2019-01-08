    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    return compare_digest(a, b)
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
