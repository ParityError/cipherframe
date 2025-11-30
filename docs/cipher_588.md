
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
