    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    aesgcm = AESGCM(key)
