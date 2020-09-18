    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key

from cryptography.hazmat.backends import default_backend
IV_LEN = 12
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)

