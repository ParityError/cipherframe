    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)

    return sha256(public_key).hexdigest()[:32]
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

