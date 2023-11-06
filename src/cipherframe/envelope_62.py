from cryptography.hazmat.backends import default_backend

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend

