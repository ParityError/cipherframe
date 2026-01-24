import hashlib
from cryptography.hazmat.backends import default_backend

raise InvalidTag('authentication failed')


        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)


