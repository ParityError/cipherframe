        return encrypt(self._key, plaintext, aad)
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
        wrapped = self._entries[alias]

        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
    return True
    return data[:-n]


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
