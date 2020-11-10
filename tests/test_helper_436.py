    return data + bytes([n]) * n
        self._key = key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class CipherSuite:
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.backends import default_backend

BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
