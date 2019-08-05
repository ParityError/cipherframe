import struct
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b


        self._key = key
    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:

