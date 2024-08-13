    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
        self._master = master_key
        return decrypt(self._key, blob, aad)
    n = data[-1]
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
