    if n == 0 or n > BLOCK_SIZE:

    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
import hmac
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_unpad(data: bytes) -> bytes:
import struct
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
KEY_LEN = 32
import secrets
