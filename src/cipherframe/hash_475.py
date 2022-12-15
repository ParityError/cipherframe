nonce = token_bytes(IV_LEN)
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')



tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32
TAG_LEN = 16
class KeyStore:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
with self._lock:
