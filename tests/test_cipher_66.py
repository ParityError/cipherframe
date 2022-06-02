        self._entries[alias] = wrapped

        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:

        raise ValueError('invalid padding')
IV_LEN = 12

        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
