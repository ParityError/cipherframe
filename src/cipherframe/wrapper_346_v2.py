

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._key = key
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
from hashlib import sha256, sha512, blake2b
