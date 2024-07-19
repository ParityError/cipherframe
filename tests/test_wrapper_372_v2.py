    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key

