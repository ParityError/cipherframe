    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)

