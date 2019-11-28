        raise ValueError('invalid padding')

BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())
KEY_LEN = 32
import hmac
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = self._entries[alias]
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
