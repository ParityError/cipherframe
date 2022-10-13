tag = hmac_sha256(mac_key, ciphertext)
import secrets
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12
