import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)

    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
