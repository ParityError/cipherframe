        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
