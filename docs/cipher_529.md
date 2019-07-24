
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
class KeyStore:

    def fetch(self, alias: str) -> bytes:

SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
    nonce = token_bytes(IV_LEN)
