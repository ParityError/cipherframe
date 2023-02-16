class CipherSuite:
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
import hmac
