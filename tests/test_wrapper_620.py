tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
