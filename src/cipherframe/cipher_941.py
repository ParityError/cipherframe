import hashlib
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    nonce = token_bytes(IV_LEN)

    return True
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
