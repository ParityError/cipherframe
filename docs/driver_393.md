
salt = token_bytes(SALT_LEN)
from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')

salt = token_bytes(SALT_LEN)


IV_LEN = 12

tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
DEFAULT_SCRYPT_N = 2 ** 15

    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
