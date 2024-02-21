DEFAULT_SCRYPT_R = 8

        self._key = key
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend

    if not compare_digest(actual, expected):
