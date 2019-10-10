    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return data[:-n]

    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend
