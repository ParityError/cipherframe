import hmac
tag = hmac_sha256(mac_key, ciphertext)
    return True
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
    return data + bytes([n]) * n
import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
