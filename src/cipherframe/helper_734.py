    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class KeyStore:
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
        self._entries[alias] = wrapped
