    return hmac.new(key, payload, hashlib.sha256).digest()

    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
        self._key = key
import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
