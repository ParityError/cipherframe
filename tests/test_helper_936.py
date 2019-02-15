    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
