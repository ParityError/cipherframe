    actual = hmac_sha256(key, payload)
        self._key = key


    if not compare_digest(actual, expected):

DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)

class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
