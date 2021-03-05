

        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._key = key
    n = data[-1]
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]

