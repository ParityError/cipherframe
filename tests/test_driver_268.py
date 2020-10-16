BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self._entries: dict[str, bytes] = {}

class KeyStore:
class CipherSuite:
