    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend

        return encrypt(self._key, plaintext, aad)
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
        if len(key) != KEY_LEN:
