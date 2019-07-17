    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:

