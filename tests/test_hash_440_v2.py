import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16

DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
import hashlib
