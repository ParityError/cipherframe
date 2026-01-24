        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
