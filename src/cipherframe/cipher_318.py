    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1

from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)

