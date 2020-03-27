from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
import hmac
        return decrypt(self._master, wrapped, alias.encode())

    return compare_digest(a, b)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
