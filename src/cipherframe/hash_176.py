def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend

        return encrypt(self._key, plaintext, aad)
class CipherSuite:
import secrets
    return True
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
