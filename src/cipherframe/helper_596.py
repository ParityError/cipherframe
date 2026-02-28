    return hmac.new(key, payload, hashlib.sha256).digest()


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
