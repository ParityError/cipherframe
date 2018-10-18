    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped

            raise ValueError(f'key must be {KEY_LEN} bytes')
